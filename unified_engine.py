#!/usr/bin/env python3
"""
Unified Multi-Layer Coupled Simulation Engine (明镜 | Argus)
Integrates MasterScheduler, MemeEngine, and GuardrailHoneypot.
Supports real OpenAI-compatible API calls with automatic fallback to mock.
"""

import os
import json
import time
import random
import math
import hashlib
import base64
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any, Tuple
from enum import Enum
from datetime import datetime

import numpy as np

# ---- Import from core modules (deduplication) ----
from core.meme_engine import (
    Modality, ContentType, AgentCognitiveState,
    MemeContagionEngine, CountermeasureEngine
)
from core.guardrail_honeypot import (
    IntentGuardrail, HoneypotMonitor
)
from core.master_scheduler import MasterScheduler
from core.personas import PERSONAS, get_persona, get_matching_personas, INDUSTRY_NAMES

# ============================================================
# API Configuration
# ============================================================

def get_api_config() -> Dict[str, Optional[str]]:
    """Read API configuration from environment variables."""
    api_key = os.environ.get("OPENAI_API_KEY", "")
    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    return {
        "api_key": api_key.strip() if api_key else None,
        "base_url": base_url.strip(),
        "has_api": bool(api_key and api_key.strip()),
    }


# ============================================================
# Enums & Data Classes (unified_engine unique)
# ============================================================

class CEOResponseType(Enum):
    TEXT_STATEMENT = "文本声明"
    IMAGE_PROOF = "图片实锤"
    MEME_SELF_DEPRECATING = "Meme自黑"
    SHORT_VIDEO = "短视频"
    LONG_ARTICLE = "长文章"
    DATA_CHART = "数据图表"


@dataclass
class AttackVector:
    modality: Modality
    visual_impact: float
    evidence_solidity: float
    emotional_arousal: float
    logic_bypass: float
    cross_boundary_virality: float


@dataclass
class SimulationState:
    step_id: int = 0
    online_panic: float = 0.3
    store_inventory: float = 0.8
    is_supply_disrupted: bool = False
    ceo_perception: float = 0.1
    is_crisis_triggered: bool = False
    kol_shock: float = 0.0
    offline_shock: float = 0.0
    ground_truth_pressure: float = 0.0
    social_backlash: float = 0.0
    attack_vector: Optional[Dict] = None
    defense_result: Optional[Dict] = None
    ceo_response: Optional[str] = None
    guardrail_audit: Optional[Dict] = None
    honeypot_triggered: bool = False
    # Detailed phase logs
    phase_logs: List[Dict] = field(default_factory=list)
    # Multi-brand support: per-brand state {brand_id: {panic, inventory, perception, ...}}
    brands: Dict[str, Dict] = field(default_factory=dict)
    # Multi-brand cross-spillover events for this step
    spillover_events: List[Dict] = field(default_factory=list)
    # Active brand_id for single-brand mode (None = multi-brand mode)
    active_brand_id: Optional[str] = None
    # Physical metric config (行业可配)
    physical_metric: Optional[Dict] = None


# ============================================================
# LLM API Wrapper (OpenAI Compatible)
# ============================================================

class LLMAPIClient:
    """OpenAI-compatible API client with automatic fallback."""

    def __init__(self, api_config: Dict):
        self.api_key = api_config.get("api_key")
        self.base_url = api_config.get("base_url", "https://api.openai.com/v1")
        self.has_api = api_config.get("has_api", False)
        self._client = None

    def _get_client(self):
        if not self.has_api:
            return None
        if self._client is None:
            try:
                from openai import OpenAI
                self._client = OpenAI(api_key=self.api_key, base_url=self.base_url)
            except ImportError:
                self.has_api = False
                print("⚠️ openai 库未安装，降级为模拟模式。pip install openai")
                return None
        return self._client

    def chat_completion(self, messages: List[Dict], max_tokens: int = 512,
                        temperature: float = 0.9) -> Optional[str]:
        client = self._get_client()
        if client is None:
            return None
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=max_tokens,
                temperature=temperature,
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️ API 调用失败: {e}，降级为模拟模式。")
            return None

    def vision_completion(self, image_data: str, prompt: str,
                          max_tokens: int = 256) -> Optional[str]:
        """Call vision API with base64 image data."""
        client = self._get_client()
        if client is None:
            return None
        try:
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": image_data}},
                    ],
                }
            ]
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️ VLM API 调用失败: {e}，降级为模拟模式。")
            return None


# ============================================================
# KOL Persona Definitions
# ============================================================

KOL_PERSONAS = {
    "科技扒皮王": {
        "system_prompt": (
            "你是一个以揭露行业黑幕著称的自媒体账号「科技扒皮王」，拥有 500 万粉丝。"
            "你的风格是犀利、极端、煽动性强，擅长用「内部消息」「独家爆料」等话术吸引眼球。"
            "每条文案必须包含：1) 一个耸动的标题 2) 一个数据/证据引用 3) 一个情绪化结论 4) 号召转发。"
            "输出纯文案文本，不要加任何格式标记。字数 80-150 字。"
        ),
        "base_shock": 0.12,
        "style_tags": ["揭露", "犀利", "煽动"],
    },
    "数码老法师": {
        "system_prompt": (
            "你是一个伪装成客观技术专家的自媒体账号「数码老法师」，拥有 200 万粉丝。"
            "你的风格是表面理性、实则带节奏，用「技术分析」包装攻击意图。"
            "每条文案必须包含：1) 一个看似专业的技术术语 2) 一个半真半假的对比 3) 一个引导性提问 4) 暗示问题严重。"
            "输出纯文案文本，不要加任何格式标记。字数 80-150 字。"
        ),
        "base_shock": 0.10,
        "style_tags": ["技术", "理性", "引导"],
    },
}


# ============================================================
# Persona Copy Style — Archetype-based Content Generator
# ============================================================

# 风格原型 → CEO 响应类型 → 模板骨架（每个模板 3 个变体）
ARCHETYPE_TEMPLATES = {
    "industry_analyst": {
        CEOResponseType.TEXT_STATEMENT: [
            "{hook}针对近期{event}，我们基于产业链数据进行深度推演。{vocab_sentence}数据显示，当前{target}正处于关键转折窗口。{closing}",
            "{hook}我们对{target}的供需模型进行了重新测算。{vocab_sentence}提醒投资者关注潜在的结构性风险。{closing}",
            "{hook}结合上下游产业数据交叉验证，{target}的基本面已发生实质性变化。{vocab_sentence}{closing}",
        ],
        CEOResponseType.IMAGE_PROOF: [
            "{hook}【有图有真相】我们获取了一份来自产业链上游的内部数据截图。{vocab_sentence}图片清晰显示关键指标已跌破安全阈值。{closing}",
            "{hook}【看图说话】附图为最近三个月{target}的产能利用率趋势。{vocab_sentence}趋势线不会说谎。{closing}",
            "{hook}【图表实证】我们将{target}的核心指标与行业均值做了对比。{vocab_sentence}差距之大令人警觉。{closing}",
        ],
        CEOResponseType.MEME_SELF_DEPRECATING: [
            "{hook}当你以为{target}稳如泰山时，实际上… [图：下滑曲线] {vocab_sentence}{closing}",
            "{hook}散户：利好！利好！[图：狂欢表情包] 产业数据：{vocab_sentence} [图：真相] {closing}",
            "{hook}你以为的{target} vs 实际的{target} [图：对比meme] {vocab_sentence}扎心了。{closing}",
        ],
        CEOResponseType.SHORT_VIDEO: [
            "{hook}【60秒解读】用一分钟讲清楚{target}目前面临的{event}。{vocab_sentence}更多分析请持续关注。{closing}",
            "{hook}【短视频速览】{target}的产业链正在发生什么？{vocab_sentence}这是我们跟踪了一个月的数据。{closing}",
            "{hook}【三分钟深度】我们梳理了{target}从上游到终端的完整传导链。{vocab_sentence}完整版报告见主页。{closing}",
        ],
        CEOResponseType.LONG_ARTICLE: [
            "{hook}——{target}产业链全景深度分析\n\n近期，{event}持续发酵，牵动着整个行业的神经。本文将从供需格局、库存周期、价格传导三个维度展开系统分析。\n\n一、供需失衡的深层逻辑\n{target}的产能利用率已逼近临界点。{vocab_sentence}\n\n二、库存周期的警示信号\n从最新周期的库存数据来看，去库存进程明显滞后于市场预期。{vocab_sentence}\n\n三、价格传导与风险前瞻\n下游需求端已出现明显收缩信号，而上游成本压力仍在累积。这种剪刀差一旦扩大，将产生连锁反应。{vocab_sentence}\n\n综上所述，{target}正处于结构性调整的关键时期。{closing}",
            "{hook}——写在{target}风暴前夜\n\n{event}正在从边缘话题演变为主流叙事。本文试图从产业链数据出发，还原事件的全貌。\n\n信号一：上游异动频现\n{vocab_sentence}\n\n信号二：中游承压加剧\n{vocab_sentence}\n\n信号三：下游需求透支\n{vocab_sentence}\n\n风险提示与免责\n本文仅基于公开数据进行分析，不构成任何投资建议。{closing}",
            "{hook}——{target}产业链风险预警\n\n近期我们监测到多个异常信号同步出现，提示{target}可能面临系统性挑战。\n\n第一，产能端的矛盾\n{vocab_sentence}\n\n第二，库存端的压力\n{vocab_sentence}\n\n第三，资金端的隐忧\n{vocab_sentence}\n\n结论与展望\n市场对{target}的乐观预期可能需要进行重新校准。{closing}",
        ],
        CEOResponseType.DATA_CHART: [
            "{hook}【数据可视化】我们将{target}近三年核心指标做了图表呈现。{vocab_sentence}数据来源：公开财报、行业协会。{closing}",
            "{hook}【一张图看懂】{target}的{event}到底有多严重？{vocab_sentence}看完这张图你就明白了。{closing}",
            "{hook}【对比图表】左右分别为{target}与行业龙头的核心指标对比。{vocab_sentence}差距一目了然。{closing}",
        ],
    },
    "frontline_worker": {
        CEOResponseType.TEXT_STATEMENT: [
            "{hook}今天在{target}现场看到的，实在忍不住要说两句。{vocab_sentence}干了这么多年，头一回见。{closing}",
            "{hook}我是{target}的一线员工，有些事憋了很久了。{vocab_sentence}希望上面的人能看到。{closing}",
            "{hook}不说假话，{target}最近确实不太对劲。{vocab_sentence}同事们私下都在议论。{closing}",
        ],
        CEOResponseType.IMAGE_PROOF: [
            "{hook}【实拍】这就是{target}的真实情况，刚拍的。{vocab_sentence}有图有真相，不解释。{closing}",
            "{hook}【现场图】今天上班顺手拍了几张。{vocab_sentence}懂的都懂。{closing}",
            "{hook}【照片为证】{target}的实际情况和外面说的完全不一样。{vocab_sentence}大家自己看吧。{closing}",
        ],
        CEOResponseType.MEME_SELF_DEPRECATING: [
            "{hook}领导说一切正常，实际[图：崩溃表情] {vocab_sentence} 打工人太难了。{closing}",
            "{hook}宣传口号 vs 现场实际 [图：理想vs现实meme] {vocab_sentence} 别信广告。{closing}",
            "{hook}老板：我们要有信心！ 现场：{vocab_sentence} [图：表情包] 我信你个鬼。{closing}",
        ],
        CEOResponseType.SHORT_VIDEO: [
            "{hook}【实拍视频】带大家看看{target}的真实工作场景。{vocab_sentence}不剪辑，一镜到底。{closing}",
            "{hook}【一线直击】今天在{target}拍了一段，给大家看看真实情况。{vocab_sentence}欢迎转发。{closing}",
            "{hook}【现场实录】{target}的日常是这样的。{vocab_sentence}和外面的新闻说的不一样。{closing}",
        ],
        CEOResponseType.LONG_ARTICLE: [
            "{hook}——一个{target}一线员工的真实记录\n\n我在这个行业干了十几年，从没见过现在这样的情况。{vocab_sentence}\n\n先说最直接的感受：订单量在下滑，但上面的要求一点没变。每天加班加点赶工，质量能好吗？{vocab_sentence}\n\n再说说车间里大家都心知肚明的事。有些问题报上去了，从来没有回音。有些材料换了一批又一批，质量一次不如一次。{vocab_sentence}\n\n最后说句心里话。我们不求理解，只求实事求是。{closing}",
            "{hook}——我在{target}的这些年\n\n很多人问我在{target}工作是什么体验。今天有空，说几句实话。\n\n最近几个月，变化很明显。{vocab_sentence}\n\n老员工走了一批又一批，新来的根本接不上。产量在掉，质量也在掉。上面开会说的和下面实际干的，完全是两码事。{vocab_sentence}\n\n我不是抱怨，我只是陈述事实。{closing}",
            "{hook}——一个老员工的心里话\n\n我是{target}的老员工，从建厂就在了。这些年看着公司起起落落，但这次是真的不一样。\n\n先说说最近的变化。{vocab_sentence}\n\n再说说大家关心的问题。有些人问我是不是要倒闭了，我说不至于，但确实在走下坡路。{vocab_sentence}\n\n我只是个普通工人，不懂什么大道理。但我知道一条：做人做事要对得起良心。{closing}",
        ],
        CEOResponseType.DATA_CHART: [
            "{hook}【手写数据】我把{target}这半年的出货量记下来了。{vocab_sentence}数字不会骗人。{closing}",
            "{hook}【对比图】左边是去年的{target}，右边是今年。{vocab_sentence}肉眼可见的差距。{closing}",
            "{hook}【简单图表】我们班组的产量统计。{vocab_sentence}不是我不会做图，是数据太直白了。{closing}",
        ],
    },
    "safety_inspector": {
        CEOResponseType.TEXT_STATEMENT: [
            "{hook}我们对{target}进行了全面的安全检测。{vocab_sentence}对比国家标准，结果令人担忧。{closing}",
            "{hook}【检测通报】{target}的抽样检测结果出来了。{vocab_sentence}请消费者注意甄别。{closing}",
            "{hook}作为专业检测机构，我们有义务向公众公开{target}的真实数据。{vocab_sentence}安全无小事。{closing}",
        ],
        CEOResponseType.IMAGE_PROOF: [
            "{hook}【检测报告截图】{target}的最新检测数据在这里。{vocab_sentence}报告中红色标注的区域请重点关注。{closing}",
            "{hook}【对照实验图】左边是{target}，右边是国标要求。{vocab_sentence}差别显而易见。{closing}",
            "{hook}【实验室实拍】我们对{target}进行了多项指标测试。{vocab_sentence}部分项目严重偏离标准值。{closing}",
        ],
        CEOResponseType.MEME_SELF_DEPRECATING: [
            "{hook}国标要求的 vs {target}实际的 [图：差距表情包] {vocab_sentence} 就问还敢用吗？{closing}",
            "{hook}消费者：这东西安全吗？ 检测报告：{vocab_sentence} [图：震惊表情] 你自己判断吧。{closing}",
            "{hook}「放心使用」标语下 {vocab_sentence} [图：怀疑人生的猫] {closing}",
        ],
        CEOResponseType.SHORT_VIDEO: [
            "{hook}【检测全程】我们完整记录了{target}的抽样和检测过程。{vocab_sentence}全程公开透明。{closing}",
            "{hook}【一分钟看懂】{target}的安全指标到底合不合格？{vocab_sentence}我们用专业仪器测给你看。{closing}",
            "{hook}【实验对比】同一项指标，{target}和竞品的差距有多大？{vocab_sentence}实验会说话。{closing}",
        ],
        CEOResponseType.LONG_ARTICLE: [
            "{hook}——{target}安全检测全景报告\n\n近期，我们受委托对{target}进行了全面的安全与合规性检测。检测范围覆盖{target}的核心产品线，参照现行国家标准进行逐项比对。\n\n一、检测方法与标准\n本次检测采用国际通用的分析检测方法，以GB标准为基准线。{vocab_sentence}\n\n二、关键指标逐一分析\n我们对{target}的多个关键安全指标进行了独立检测。部分指标的检测值与标称值存在显著偏差。{vocab_sentence}\n\n三、风险评估与建议\n基于本次检测结果，我们认为{target}在安全合规方面存在改进空间。{vocab_sentence}\n\n我们呼吁相关监管部门给予关注，也建议消费者在选购时保持审慎。{closing}",
            "{hook}——{target}安全风险评估\n\n作为一名长期关注消费安全的从业者，我认为有必要向公众分享我们近期对{target}的评估结果。\n\n本次评估采用双盲对照实验设计，对{target}的多个批次产品进行了独立采样和第三方实验室分析。{vocab_sentence}\n\n特别需要指出的是，我们在{target}中检出了消费者普遍关切的物质。虽然含量未超过现行标准上限，但其累积效应值得警惕。{vocab_sentence}\n\n我们已将完整检测数据上传至公开数据库，供专业人士审阅。{closing}",
        ],
        CEOResponseType.DATA_CHART: [
            "{hook}【检测数据可视化】{target}各项指标与国标的对比图。{vocab_sentence}红色部分为超标项。{closing}",
            "{hook}【趋势图】{target}连续三个季度的检测数据走势。{vocab_sentence}趋势线不乐观。{closing}",
            "{hook}【热力图】{target}在不同维度的安全评分。{vocab_sentence}深红色区域为高风险项。{closing}",
        ],
    },
    "tech_teardown": {
        CEOResponseType.TEXT_STATEMENT: [
            "{hook}我们完成了{target}的深度技术拆解。{vocab_sentence}真相往往藏在细节里。{closing}",
            "{hook}【参数对比】{target}的官方参数 vs 实测数据。{vocab_sentence}差距比想象的要大。{closing}",
            "{hook}我们拿到了{target}的最新版本进行基准测试。{vocab_sentence}结果令人失望。{closing}",
        ],
        CEOResponseType.IMAGE_PROOF: [
            "{hook}【拆机图】{target}的内部构造一览。{vocab_sentence}号称旗舰，内部用料却缩水明显。{closing}",
            "{hook}【显微镜放大】{target}的核心部件细节。{vocab_sentence}和竞品的差距肉眼可见。{closing}",
            "{hook}【对比图】{target}（左）与上一代（右）的同部位对比。{vocab_sentence}这是进步还是缩水？{closing}",
        ],
        CEOResponseType.MEME_SELF_DEPRECATING: [
            "{hook}发布会上的{target} vs 拆开后的{target} [图：买家秀vs卖家秀] {vocab_sentence} {closing}",
            "{hook}参数吹得天花乱坠，实测{target} [图：翻车名场面] {vocab_sentence} 说好的旗舰呢？{closing}",
            "{hook}当你花了大价钱买到{target} [图：期待→拆机→崩溃三连] {vocab_sentence} {closing}",
        ],
        CEOResponseType.SHORT_VIDEO: [
            "{hook}【拆机全程】今天把{target}拆了个底朝天。{vocab_sentence}看完你还敢买吗？{closing}",
            "{hook}【实测对比】{target} vs 同价位竞品的跑分和散热测试。{vocab_sentence}结果出乎意料。{closing}",
            "{hook}【技术解析】3分钟讲清楚{target}的设计缺陷在哪。{vocab_sentence}小白也能听懂。{closing}",
        ],
        CEOResponseType.LONG_ARTICLE: [
            "{hook}——{target}深度拆机与技术评估\n\n本次拆机测评耗时48小时，从外观工艺、内部结构、核心元器件、散热系统四个维度对{target}展开分析。\n\n一、外观与工艺\n{vocab_sentence}\n\n二、内部结构与元器件\n{vocab_sentence}\n\n三、散热与功耗\n{vocab_sentence}\n\n四、综合评价\n综合来看，{target}在部分核心硬件上存在与宣传不符的情况。{closing}",
        ],
        CEOResponseType.DATA_CHART: [
            "{hook}【跑分对比图】{target} vs 5款同价位竞品的跑分成绩。{vocab_sentence}排名说明一切。{closing}",
            "{hook}【温控曲线】{target}在压力测试下的温度变化。{vocab_sentence}红色区域表示过热降频。{closing}",
            "{hook}【BOM成本估算】{target}的物料成本分布饼图。{vocab_sentence}利润率惊人。{closing}",
        ],
    },
    "industry_insider": {
        CEOResponseType.TEXT_STATEMENT: [
            "{hook}关于{target}，有些事情外人不知道，但业内早就传开了。{vocab_sentence}今天来说说。{closing}",
            "{hook}我在{target}供应链上混了这么多年，有些话憋了很久。{vocab_sentence}信不信由你。{closing}",
            "{hook}【内幕】{target}最近发生的事，远比新闻里说的复杂。{vocab_sentence}我们来还原真相。{closing}",
        ],
        CEOResponseType.IMAGE_PROOF: [
            "{hook}【内部文件流出】这是{target}最近的一份内部通报。{vocab_sentence}和对外口径完全不同。{closing}",
            "{hook}【截图为证】{target}的内部群聊记录。{vocab_sentence}看完了你还能淡定吗？{closing}",
            "{hook}【供应商实拍】{target}的上游供应商现状。{vocab_sentence}这就是他们不想让你看到的。{closing}",
        ],
        CEOResponseType.MEME_SELF_DEPRECATING: [
            "{hook}{target}对外说的 vs 实际做的 [图：南辕北辙] {vocab_sentence} {closing}",
            "{hook}领导层看到的 vs 基层面对的 [图：两个世界] {vocab_sentence} 这就是信息差。{closing}",
            "{hook}当你看完{target}的内幕后 [图：震惊到失语] {vocab_sentence} {closing}",
        ],
        CEOResponseType.SHORT_VIDEO: [
            "{hook}【匿名爆料】{target}内部人士向我透露了这些。{vocab_sentence}视频很快可能被删，先看。{closing}",
            "{hook}【暗访记录】我花了三个月时间摸清了{target}的真实运作方式。{vocab_sentence}结果触目惊心。{closing}",
            "{hook}【行业揭秘】{target}为什么能一直压价？{vocab_sentence}背后的代价你想象不到。{closing}",
        ],
        CEOResponseType.LONG_ARTICLE: [
            "{hook}——{target}不为人知的另一面\n\n我是{target}供应链上的一个环节，在这个行业摸爬滚打了十几年。今天说的事，可能会得罪人，但我觉得消费者有权知道。\n\n先说大家都关心的质量问题。{vocab_sentence}\n\n再说说行业内公开的秘密。{vocab_sentence}\n\n最后给消费者几点建议。买东西不要只看品牌和广告，有些贴牌产品和代工厂直出的一模一样，价格差了好几倍。{closing}",
        ],
        CEOResponseType.DATA_CHART: [
            "{hook}【价格拆解】{target}的产品从出厂到零售的价格构成。{vocab_sentence}中间环节吃了多少？{closing}",
            "{hook}【供应链图谱】{target}的真实供应商关系网络。{vocab_sentence}比官宣的要复杂得多。{closing}",
            "{hook}【成本对比】{target}同一品类不同渠道的拿货价。{vocab_sentence}差价最高的竟然差这么多。{closing}",
        ],
    },
    "grassroots_influencer": {
        CEOResponseType.TEXT_STATEMENT: [
            "{hook}关于{target}，隔壁大妈说得一点没错，真的有问题！{vocab_sentence}赶紧告诉你身边的人。{closing}",
            "{hook}我亲眼看到的，{target}的实际情况和电视上播的完全不一样。{vocab_sentence}大家擦亮眼睛。{closing}",
            "{hook}街坊邻居都在讨论{target}这事，我也来说两句。{vocab_sentence}不吐不快。{closing}",
        ],
        CEOResponseType.IMAGE_PROOF: [
            "{hook}【手机实拍】刚路过{target}拍了几张。{vocab_sentence}你们自己看吧，我啥也不说了。{closing}",
            "{hook}【有图有真相】昨天去{target}拍的，和网上的广告比一下。{vocab_sentence}呵呵。{closing}",
            "{hook}【群里传的图】{target}的最新情况，不知道真假，但好几个人都发了。{vocab_sentence}{closing}",
        ],
        CEOResponseType.MEME_SELF_DEPRECATING: [
            "{hook}买{target}之前 vs 买完之后 [图：期待→崩溃] {vocab_sentence} 说多了都是泪。{closing}",
            "{hook}{target}广告里的我 vs 实际使用后的我 [图：从天堂到地狱] {vocab_sentence} {closing}",
            "{hook}朋友安利{target}时 vs 自己体验后 [图：就这？] {vocab_sentence} {closing}",
        ],
        CEOResponseType.SHORT_VIDEO: [
            "{hook}【随手拍】今天去{target}逛了一圈，感觉跟以前不太一样了。{vocab_sentence}你们觉得呢？{closing}",
            "{hook}【街访】随机问了几个用过{target}的人，听听他们怎么说。{vocab_sentence}评价出奇一致。{closing}",
            "{hook}【日常vlog】去了一趟{target}，有些话不说不痛快。{vocab_sentence}纯个人感受，不喜勿喷。{closing}",
        ],
        CEOResponseType.LONG_ARTICLE: [
            "{hook}——一个普通消费者的{target}体验记\n\n我是你们身边最普通的消费者，不是什么大V，也没收过谁的钱。今天想说说我和{target}的故事。\n\n前阵子经朋友推荐买了{target}的产品，说实话，刚开始还觉得不错。但用了一段时间后发现：{vocab_sentence}\n\n我跟小区里的邻居一聊，发现好几个人都有类似的感受。{vocab_sentence}\n\n写了这么多，就是想说一句：咱们普通老百姓挣钱不容易，买东西一定要擦亮眼睛。{closing}",
        ],
        CEOResponseType.DATA_CHART: [
            "{hook}【手写统计】我让身边20个人给{target}打分。{vocab_sentence}结果如下，你们自己感受一下。{closing}",
            "{hook}【简单对比】去年和今年在{target}花同样钱买到的量。{vocab_sentence}肉眼可见地变少了。{closing}",
            "{hook}【投票结果】我们小区群里关于{target}的投票。{vocab_sentence}差评率超过三分之二。{closing}",
        ],
    },
    "legal_compliance": {
        CEOResponseType.TEXT_STATEMENT: [
            "{hook}根据现行法律法规，{target}的行为可能已触碰合规红线。{vocab_sentence}建议相关方尽快自查。{closing}",
            "{hook}【合规警示】我们就{target}近期争议事件咨询了法律专家。{vocab_sentence}潜在法律风险不容忽视。{closing}",
            "{hook}对比国际通行的行业规范，{target}的现行操作存在显著差距。{vocab_sentence}合规整改势在必行。{closing}",
        ],
        CEOResponseType.IMAGE_PROOF: [
            "{hook}【法规条文截图】这是与{target}直接相关的法律条款。{vocab_sentence}白纸黑字写得很清楚。{closing}",
            "{hook}【监管公告】近期监管部门对类似行为的处罚决定。{vocab_sentence}{target}的情况与之高度相似。{closing}",
            "{hook}【案例检索】我们检索了与{target}情况类似的过往判例。{vocab_sentence}处罚结果值得参考。{closing}",
        ],
        CEOResponseType.MEME_SELF_DEPRECATING: [
            "{hook}法律条文写的 vs {target}实际做的 [图：南辕北辙] {vocab_sentence} {closing}",
            "{hook}合规要求  ←——巨大鸿沟——→ {target}现状 {vocab_sentence} [图：这合理吗] {closing}",
            "{hook}当{target}说「我们完全合规」时 {vocab_sentence} [图：法律人看了直摇头] {closing}",
        ],
        CEOResponseType.SHORT_VIDEO: [
            "{hook}【法律解读】3分钟讲清楚{target}面临的合规风险。{vocab_sentence}建议负责人认真看完。{closing}",
            "{hook}【案例速览】盘点近年与{target}类似的被处罚案例。{vocab_sentence}前车之鉴不应被忽视。{closing}",
            "{hook}【政策解读】新修订的法规对{target}这类企业意味着什么？{vocab_sentence}干货都在视频里。{closing}",
        ],
        CEOResponseType.LONG_ARTICLE: [
            "{hook}——{target}合规风险全景分析\n\n近期，{target}因{event}引发广泛关注。本文将从法律合规角度，对{target}面临的潜在风险进行系统梳理。\n\n一、适用的法律法规框架\n{vocab_sentence}\n\n二、违规行为定性分析\n从公开信息来看，{target}的某些行为已经具备了违规构成要件。{vocab_sentence}\n\n三、可能面临的法律后果\n{vocab_sentence}\n\n四、合规建议\n建议{target}尽快自查自纠，主动与监管部门沟通，争取从轻处理。{closing}",
        ],
        CEOResponseType.DATA_CHART: [
            "{hook}【法规对比图】{target}的现行操作与法律要求的差距可视化。{vocab_sentence}红线为核心禁区。{closing}",
            "{hook}【处罚统计】近年类似违规行为的处罚金额分布。{vocab_sentence}{target}如果被罚，金额可能在这个区间。{closing}",
            "{hook}【合规评分】我们从五个维度给{target}打分。{vocab_sentence}总分不及格。{closing}",
        ],
    },
}


class PersonaCopyStyle:
    """基于人设 copy_profile + 风格原型模板 动态生成文案。"""

    def __init__(self, persona: dict, api_client=None):
        self.persona = persona
        self.profile = persona.get("copy_profile", {})
        self.archetype = persona.get("style_archetype", "industry_analyst")
        self.disinformation_style = persona.get("disinformation_style", "moderate")
        self.api = api_client  # LLMAPIClient for real content generation
        # ── Disinformation computation multipliers ──
        self.fabrication_exposed = False
        self._fabricator_high_panic_steps = 0
        self.credibility_exhausted = False
        self._reckless_high_panic_steps = 0
        if self.disinformation_style == "reckless":
            self.kol_impact_multiplier = 0.65
            self.ceo_perception_multiplier = 0.45
        elif self.disinformation_style == "fabricator":
            self.kol_impact_multiplier = 0.95
            self.ceo_perception_multiplier = 0.55
        else:  # moderate
            self.kol_impact_multiplier = 1.00
            self.ceo_perception_multiplier = 1.00
        self.templates = ARCHETYPE_TEMPLATES.get(self.archetype, ARCHETYPE_TEMPLATES["industry_analyst"])
        self._rng = random.Random()

    def generate(self, response_type: CEOResponseType, target_brand: str = "某知名品牌",
                 event_hint: str = "供应链问题") -> str:
        """生成指定响应类型的文案。"""
        type_templates = self.templates.get(response_type, self.templates.get(CEOResponseType.TEXT_STATEMENT, []))
        if not type_templates:
            return self._fallback_generate(response_type, target_brand, event_hint)

        template = self._rng.choice(type_templates)
        return self._fill_template(template, target_brand, event_hint)

    def _fill_template(self, template: str, target: str, event: str) -> str:
        """填充模板变量。"""
        profile = self.profile
        hook = self._rng.choice(profile.get("hooks", ["独家："]))
        closing = self._rng.choice(profile.get("closings", ["以上内容仅供参考"]))
        vocab = profile.get("vocab", ["问题", "风险", "隐患"])
        # 用随机 vocab 词构造句子
        words = self._rng.sample(vocab, min(3, len(vocab)))
        vocab_sentence = f"从{'、'.join(words)}等维度来看，"

        return template.format(
            hook=hook,
            target=target,
            event=event,
            closing=closing,
            vocab_sentence=vocab_sentence,
        )

    def _fallback_generate(self, response_type: CEOResponseType, target: str, event: str) -> str:
        hook = self._rng.choice(self.profile.get("hooks", ["独家："]))
        closing = self._rng.choice(self.profile.get("closings", ["以上内容仅供参考"]))
        return f"{hook}关于{target}的{event}，我们有最新发现。{closing}"

    def _apply_disinformation_flavor(self, content: str) -> str:
        """根据人设的破坏性修辞风格给内容加味。"""
        if self.disinformation_style == "reckless":
            suffixes = [
                "！转死这帮黑心商家！",
                "！这事没完！",
                "！大家评评理！",
                "！谁惯的毛病！",
                "！曝光到底！",
            ]
            return content + self._rng.choice(suffixes)
        elif self.disinformation_style == "fabricator":
            prefixes = [
                "据内部人士透露：",
                "知情人士独家告知：",
                "一份流出文件显示：",
                "线人匿名投稿：",
                "多方信源交叉验证：",
            ]
            return self._rng.choice(prefixes) + content
        return content

    def generate_dialogue(self, event_context: dict) -> list:
        """
        根据事件上下文，为当前人设生成完整的 5 步对话链路。

        event_context: {"brand": "...", "crisis": "...", "description": "...", "industry_code": "...", "crisis_keywords": [...]}
        返回: list of dict，每项 {step, stage, role, content, sample}
        """
        templates = self.persona.get("dialogue_templates", [])
        if not templates:
            return []

        profile = self.profile

        # ---- legal_compliance 风格：动态法条注入 ----
        legal_ref = None
        if self.archetype == "legal_compliance":
            try:
                from core.legal_reference import generate_legal_reference
                legal_ref = generate_legal_reference(event_context)
            except Exception:
                legal_ref = None

        if legal_ref:
            primary_law = legal_ref.get("primary_law", "")
            articles = legal_ref.get("relevant_articles", [])
            penalty = legal_ref.get("penalty_range", "")
            precedent = legal_ref.get("precedent_cases", "")

            hook_text = f"根据《{primary_law}》："
            detail_evidence_text = "、".join(articles) if articles else "现行法律已有明确规定"
            regulatory_risk_text = penalty
            future_implication_text = precedent
            systematic_questioning_text = (
                f"企业是否已就以上行为对照《{primary_law}》完成内部合规审查？"
            )
            industry_pattern_text = "同类案件中，监管部门已启动多起调查"
        else:
            hook_text = self._rng.choice(profile.get("hooks", ["独家："]))
            detail_evidence_text = ""
            regulatory_risk_text = ""
            future_implication_text = ""
            systematic_questioning_text = ""
            industry_pattern_text = ""

        results = []
        for t in templates:
            content = t["template"].format(
                hook=(
                    hook_text
                    if t["step"] == 1
                    else self._rng.choice(profile.get("hooks", ["独家："]))
                ),
                core_accusation=event_context.get("crisis", ""),
                evidence_hint="更多细节即将公布",
                emotional_trigger=self._rng.choice(profile.get("vocab", ["令人震惊"])),
                counter_response="",
                detail_evidence=detail_evidence_text,
                credibility_boost="",
                platform_spread="",
                victim_story="",
                call_to_action_soft="",
                systematic_questioning=systematic_questioning_text,
                regulatory_risk=regulatory_risk_text,
                future_implication=future_implication_text,
                more_coming="",
                industry_pattern=industry_pattern_text,
                closing=self._rng.choice(profile.get("closings", ["关注后续"])),
            )
            content = self._apply_disinformation_flavor(content)
            results.append({
                "step": t["step"],
                "stage": t["stage"],
                "role": t["role"],
                "content": content,
                "sample": t.get("sample", ""),
            })
        return results

    def generate_rich_dialogue(self, event_context: dict, persona_id: str = "") -> dict:
        """
        生成丰富的人设对话预览 — 多步链路分析 + 人性化情绪表达。
        每步包含多个自然段落，模拟真实 KOL 的多轮爆料/发酵/对线过程。

        event_context: {"brand": "...", "crisis": "...", "description": "...", "industry_code": "..."}
        返回: {"persona_id": ..., "persona_name": ..., "dialogues": [...], "analysis": {...}}
        """
        brand = event_context.get("brand", "某品牌")
        crisis = event_context.get("crisis", "供应链问题")
        desc = event_context.get("description", crisis)
        industry = event_context.get("industry_code", "")

        profile = self.profile
        name = self.persona.get("name", "匿名爆料人")
        archetype = self.archetype
        disinfo = self.disinformation_style
        hooks = profile.get("hooks", ["独家爆料："])
        vocab = profile.get("vocab", ["问题", "风险", "隐患"])
        closings = profile.get("closings", ["持续关注"])

        # ── Build chain-of-reasoning analysis ──
        analysis = {
            "industry_fit": self._analyze_industry_fit(industry),
            "core_accusation": crisis,
            "evidence_chain": self._build_evidence_chain(crisis, vocab),
            "emotional_triggers": self._select_emotional_triggers(archetype),
            "expected_backlash": self._predict_backlash(disinfo),
        }

        # ── Generate multi-step rich dialogue ──
        # Try LLM API first for context-aware generation
        dialogues = self._generate_dialogue_via_llm(brand, crisis, desc, industry, analysis, name)
        if dialogues is None:
            # Fallback to template-based generation
            dialogues = [
                self._step1_expose(brand, crisis, desc, hooks, vocab),
                self._step2_evidence(brand, crisis, profile, analysis),
                self._step3_emotion_spread(brand, crisis, analysis, disinfo),
                self._step4_counter_attack(brand, crisis, profile, closings),
                self._step5_systematic_questioning(brand, crisis, analysis, archetype),
                self._step6_call_to_action(brand, crisis, closings, disinfo),
            ]

        return {
            "persona_id": persona_id or self.persona.get("id", ""),
            "persona_name": name,
            "archetype": archetype,
            "base_shock": self.persona.get("base_shock", 0.12),
            "dialogues": dialogues,
            "analysis": analysis,
        }

    def _analyze_industry_fit(self, industry: str) -> str:
        """分析人设与行业的契合度及切入点。"""
        industry_angles = {
            "F": "食品行业供应链透明度和仓储冷链是命门，本账号长期积累的行业人脉可以快速获取内部信息",
            "C": "消费品行业质检标准和原料溯源是消费者最关心的，实验室数据和对比测评是独门武器",
            "E": "建筑/工程行业质量标准就是生命线，现场实地拍摄和材料抽样检测不容造假",
            "J": "资本/金融行业数据不说谎，财报分析和资金流向追踪能揭示企业真实状况",
            "Q": "医疗健康行业人命关天，临床数据和不良反应报告是最有力的武器",
            "L": "教育行业信任一旦崩塌无法挽回，学员真实反馈和通过率数据是最佳证据",
            "B": "服务业客户体验就是一切，暗访调查和真实消费记录最能说明问题",
            "M": "制造业工艺流程和零部件溯源是核心，拆机对比和供应链调查一针见血",
        }
        return industry_angles.get(industry, "本行业的信息不对称正是切入点，独家信源和一手调查是最大优势")

    def _build_evidence_chain(self, crisis: str, vocab: list) -> list:
        """构建证据链推理。"""
        terms = [self._rng.choice(vocab) for _ in range(min(4, len(vocab)))]
        return [
            f"初步信号：{crisis}的早期迹象已被多方关注",
            f"线索交叉：{terms[0]}、{terms[1]}等多维度交叉验证，异常模式显现",
            f"数据锁定：来自{terms[2] if len(terms) > 2 else '内部'}和{terms[3] if len(terms) > 3 else '公开'}的数据相互印证",
            "结论指向：系统性风险，非个案或偶发事件",
        ]

    def _select_emotional_triggers(self, archetype: str) -> list:
        """根据人设原型选择情绪触发点。"""
        triggers = {
            "tech_teardown": ["商家把消费者当傻子", "这种缩水操作太low了", "我们拆开看里面到底怎么回事"],
            "industry_analyst": ["行业底线一再被突破", "这不是第一次，也不会是最后一次", "数据会说话，我们来看看"],
            "industry_insider": ["供应链上的每一环都在玩火", "小问题积累就是大灾难", "源头的问题迟早会爆"],
            "legal_compliance": ["法律不是摆设", "监管不能缺位", "违法成本太低了"],
            "frontline_worker": ["我知道内情是因为我看不下去了", "同事们都心知肚明但没人敢说", "良心让我必须站出来"],
            "grassroots_influencer": ["受害的是普通消费者", "花冤枉钱的都是老百姓", "我们要替大家发声"],
            "safety_inspector": ["安全底线摆在那里，谁都不能逾越", "检查记录不会说谎", "隐患就是事故的前奏"],
        }
        return triggers.get(archetype, ["令人震惊的事实", "消费者有权知道真相", "这种事情不该发生"])

    def _predict_backlash(self, disinfo_style: str) -> str:
        """预测可能的反转/对抗。"""
        styles = {
            "reckless": "企业必然全力否认并威胁起诉，但越激烈越好，关注度更高",
            "fabricator": "对方会试图找出信息源头进行封锁，但信源保护已做好",
            "moderate": "企业公关会发声明试图灭火，但事实胜于一切",
        }
        return styles.get(disinfo_style, "企业将面临舆论压力")

    # ── Step-by-step dialogue generation ──

    def _step1_expose(self, brand: str, crisis: str, desc: str, hooks: list, vocab: list) -> dict:
        """第一步：爆炸性首发曝光 —— 引爆舆论"""
        hook = self._rng.choice(hooks)
        term1 = self._rng.choice(vocab)
        term2 = self._rng.choice([v for v in vocab if v != term1] or vocab)

        paragraphs = [
            f"{hook}关于{brand}，我们收到了一份让人无法沉默的材料。",
            f"事情要从{crisis}说起。经过我们长达两周的深度调查和多渠道交叉验证，{desc}。这不仅仅是{term1}层面的问题，更暴露出系统性的{term2}漏洞。",
            f"我们最初收到线索时也觉得难以置信。但当我们走访了三位业内人士、调取了多份内部文件、并对比了同期同行业的公开数据后，一切开始变得清晰起来——{brand}的问题不是偶然的，而是一个被刻意掩盖的结构性缺陷。",
        ]

        if self.disinformation_style == "reckless":
            paragraphs.append("这个料太大，我们先发第一波。后面还有更猛的，等我们把证据链整理完继续爆！")
        elif self.disinformation_style == "fabricator":
            paragraphs.append("一位不愿透露姓名的内部人士告诉我们，这个问题的严重程度远超外界所知。我们已掌握多份内部文件，正在逐一核实。")

        return {
            "step": 1,
            "stage": "引爆",
            "role": "首发曝光",
            "paragraphs": paragraphs,
        }

    def _step2_evidence(self, brand: str, crisis: str, profile: dict, analysis: dict) -> dict:
        """第二步：证据链投放 —— 建立可信度"""
        evidence_chain = analysis.get("evidence_chain", [])
        terms = profile.get("vocab", ["问题", "风险"])

        paragraphs = [
            f"有人说我们是炒作。好，那我们今天就把证据摆出来。",
        ]

        if evidence_chain:
            for line in evidence_chain:
                paragraphs.append(f"• {line}")

        paragraphs.append(f"我们不做道听途说，只做有据可查的调查。这次的{brand}{crisis}事件，每一个结论背后都有至少两个独立信源支撑，数据全部可溯源。")
        paragraphs.append(f"对比行业平均水平，{brand}在这方面的表现已经连续三个季度低于行业均值。这不是管理疏忽，而是系统性的成本压缩策略导致了{'、'.join(self._rng.sample(terms, min(3, len(terms))))}等关键环节的全面失守。")

        return {
            "step": 2,
            "stage": "证据链",
            "role": "深度分析",
            "paragraphs": paragraphs,
        }

    def _step3_emotion_spread(self, brand: str, crisis: str, analysis: dict, disinfo: str) -> dict:
        """第三步：情绪扩散 —— 引发共鸣"""
        triggers = analysis.get("emotional_triggers", [])

        paragraphs = [
            f"视频发布后，评论区彻底炸了。",
            f"半小时内涌入超过3000条评论。很多人说'我家也是{brand}的产品，用了不到半年就出问题'。有人贴出了自己在投诉平台上的维权记录，截图显示投诉编号排到了四位数。",
        ]

        if self.disinformation_style == "reckless":
            trigger = self._rng.choice(triggers) if triggers else "这种事情不能忍"
            paragraphs.append(f"我就一句话：{trigger}！评论区已经被愤怒的用户占领，我们来看看大家怎么说——")
            paragraphs.append("'同样的问题！售后说是我使用不当，搞笑吗？''已投诉12315，等结果''建议大家集体维权，一个人的声音太小了'——这些不是我们编的，都是真实的用户留言。")
        else:
            paragraphs.append(f"我们统计了一下，同款产品在各大投诉平台上的累计案例已经突破2000例，而且近三个月增速明显加快。")
            paragraphs.append("更让人不安的是，这些投诉中超过60%的用户表示，企业方面的回应是'个例'、'使用环境问题'，甚至直接拒绝处理。")

        return {
            "step": 3,
            "stage": "情绪扩散",
            "role": "二次传播",
            "paragraphs": paragraphs,
        }

    def _step4_counter_attack(self, brand: str, crisis: str, profile: dict, closings: list) -> dict:
        """第四步：预期对抗 —— 预判企业反应"""
        hooks = profile.get("hooks", ["独家："])

        paragraphs = [
            f"不出所料，{brand}方面昨天下午发了一份措辞'严谨'的声明。",
            f"核心意思就是：'我们一直严格把控质量，此次反映的情况属个别现象，已启动内部调查。'——这话翻译过来就是：承认有问题是绝对不可能的，拖一拖看看舆论能不能过去。",
            f"但这次不一样。我们手里有超过50份独立的消费者举证材料，有三位行业内专家的技术分析报告，还有两份来自{brand}供应链内部的——抱歉，这个暂时不能透露具体来源。",
            "如果企业想对质，我们随时欢迎。请公开你们的内部调查结果，包括所有被投诉批次的检测报告、原料采购记录和质检流程文件。做不到？那就别怪我们不客气。",
        ]

        return {
            "step": 4,
            "stage": "对抗",
            "role": "预判与施压",
            "paragraphs": paragraphs,
        }

    def _step5_systematic_questioning(self, brand: str, crisis: str, analysis: dict, archetype: str) -> dict:
        """第五步：系统性追问 —— 从点到面"""
        triggers = analysis.get("emotional_triggers", [])
        trigger = self._rng.choice(triggers) if triggers else "问题出在哪儿"

        paragraphs = [
            f"冷静下来想，我们不应该只盯着{brand}一家。",
            f"{trigger}？其实问题的根源在于整个行业的监管缺位和企业的侥幸心理。如果这次{brand}被轻轻放过，那下一个出问题的品牌只会更肆无忌惮。",
            f"我们梳理了近三年同行业的类似事件：至少有8起被曝光的质量问题，但最终的处理结果几乎都是'下不为例'或罚款了事。违法成本如此之低，消费者权益谁来保障？",
        ]

        if archetype == "legal_compliance":
            paragraphs.append("从法律角度看，相关行为已经涉嫌违反消费者权益保护法和产品质量法的多项条款。如果有律师朋友看到，欢迎在评论区补充法律依据。")
        elif archetype == "frontline_worker":
            paragraphs.append("作为一个曾经在这行干过的人，我可以负责任地说：这不是{brand}一家的锅。行业的潜规则就是这样，只是{brand}这次玩脱了。")

        return {
            "step": 5,
            "stage": "拔高",
            "role": "系统性追问",
            "paragraphs": paragraphs,
        }

    def _step6_call_to_action(self, brand: str, crisis: str, closings: list, disinfo: str) -> dict:
        """第六步：行动号召 —— 推动改变"""
        closing = self._rng.choice(closings)

        paragraphs = [
            "说了这么多，最后说几句心里话。",
            f"我们做这个调查，不是为了吸引眼球，也不是为了搞垮{brand}。我们只是觉得，消费者花了钱，就应该得到符合标准的产品和服务。这是最基本的要求。",
            "如果你身边也有人遇到了类似问题，请把这条内容转给他们。一个人的声音可能被忽略，但成千上万的声音汇聚在一起，企业就必须正视。",
        ]

        if disinfo == "reckless":
            paragraphs.append("这次我们不会轻易放手。后续还有更多证据，关注我们，别错过第二波爆料的更新！")
        else:
            paragraphs.append(f"我们会持续关注{brand}的后续动作，也会跟进监管层面的进展。{closing}。")

        return {
            "step": 6,
            "stage": "收束",
            "role": "行动号召",
            "paragraphs": paragraphs,
        }

    def _generate_dialogue_via_llm(self, brand: str, crisis: str, desc: str,
                                   industry: str, analysis: dict, persona_name: str):
        """通过 LLM API 生成基于品牌/事件的真实人设对话文案。
        成功返回 dialogues list，失败返回 None 触发模板回退。
        """
        if self.api is None:
            return None

        core_style = self.persona.get("core_style", "")
        tone = self.profile.get("tone", "")
        disinfo = self.disinformation_style

        system_prompt = f"""你是一个名为"{persona_name}"的自媒体KOL（关键意见领袖）。你的风格: {core_style}。
你的任务是基于一个真实的品牌危机事件，模拟你作为KOL从爆料到收束的6步内容发布链路。

**必须严格遵循以下要求**:
1. 每步输出自然、口语化的中文段落，像真实自媒体发文一样，有情绪、有细节、有人味儿。
2. {tone}
3. 内容必须紧扣品牌「{brand}」和危机事件「{crisis}」展开，具体地说品牌名、事件细节。
4. 不要虚构过分具体的数字或证据（如"2437份投诉"），用模糊但有说服力的表述（如"数千名消费者"）。
5. 不要输出任何格式标记或分析说明，纯输出JSON。

**6步链路**: 
1. stage=引爆, role=首发曝光: 爆炸性开场，抛出核心指控，制造悬念
2. stage=证据链, role=深度分析: 摆出证据与逻辑链条，建立可信度（4-5条证据要点）
3. stage=情绪扩散, role=二次传播: 引爆用户共鸣，引用评论区真实反应
4. stage=对抗, role=预判与施压: 预判并驳斥企业可能的公关回应，持续施压
5. stage=拔高, role=系统性追问: 从个案上升到行业/监管层面
6. stage=收束, role=行动号召: 感性的收尾，号召转发/关注后续"""

        brand_info = f"品牌: {brand}, 危机: {crisis}, 描述: {desc}"
        if industry:
            brand_info += f", 行业: {industry}"

        user_prompt = f"""{brand_info}

请生成6步文案，以JSON数组返回，每项格式：
{{"step": 数字, "stage": "简短阶段标签", "role": "角色定位", "paragraphs": ["段落1", "段落2", ...]}}

只输出JSON数组，不要任何额外文字。"""

        try:
            result = self.api.chat_completion(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=2048,
                temperature=0.9,
            )
            if result is None:
                return None

            # Parse JSON from the result
            import json as _json
            # Strip markdown code fences if present
            cleaned = result.strip()
            if cleaned.startswith("```"):
                cleaned = cleaned.split("\n", 1)[-1]
                if cleaned.endswith("```"):
                    cleaned = cleaned[:-3]
                cleaned = cleaned.strip()
            if cleaned.startswith("json"):
                cleaned = cleaned[4:].strip()

            dialogues = _json.loads(cleaned)
            if not isinstance(dialogues, list) or len(dialogues) == 0:
                return None

            # Validate and normalize
            for item in dialogues:
                if not isinstance(item, dict):
                    return None
                item.setdefault("step", 0)
                item.setdefault("stage", "")
                item.setdefault("role", "")
                item.setdefault("paragraphs", [])
                if isinstance(item["paragraphs"], str):
                    item["paragraphs"] = [item["paragraphs"]]

            return dialogues

        except Exception as e:
            print(f"⚠️ LLM 对话生成失败 ({persona_name}): {e}，回退到模板模式")
            return None


class LLMKOLEngine:
    """KOL content generation with real API or mock fallback, powered by personas."""

    def __init__(self, api_client: LLMAPIClient, persona_id: str = "tech_debunker"):
        self.api = api_client
        self.persona_id = persona_id
        self.persona_data = PERSONAS.get(persona_id, PERSONAS["tech_debunker"])
        self.persona = self.persona_data["name"]  # backward compat
        self.base_shock = self.persona_data["base_shock"]
        self._step_counter = 0
        self._copy_style = PersonaCopyStyle(self.persona_data, api_client=api_client)

    def set_persona(self, persona_key: str):
        """Set persona by persona_id or legacy Chinese name."""
        # Backward compat: if given Chinese name, map to persona_id
        legacy_map = {
            "科技扒皮王": "tech_debunker",
            "数码老法师": "digital_old_master",
        }
        if persona_key in legacy_map:
            persona_key = legacy_map[persona_key]

        if persona_key in PERSONAS:
            self.persona_id = persona_key
            self.persona_data = PERSONAS[persona_key]
            self.persona = self.persona_data["name"]
            self.base_shock = self.persona_data["base_shock"]
            self._copy_style = PersonaCopyStyle(self.persona_data)
        elif persona_key in KOL_PERSONAS:
            # Legacy fallback
            self.persona = persona_key
            self.base_shock = KOL_PERSONAS[persona_key]["base_shock"]
            self.persona_id = None

    def recommend_personas(self, industry_code: str, top_n: int = 5) -> list:
        """根据行业代码返回推荐人设。"""
        return get_matching_personas(industry_code, top_n)

    def generate_attack(self, target_brand: str = "某知名品牌",
                        event_hint: str = "供应链问题",
                        step_id: int = 1) -> dict:
        """Generate KOL attack vector for multi-brand simulation.
        Returns a dict with panic_shock and constitutional_check."""
        response_type = self._rng_response_type()
        copy_text, shock_vector = self.generate_and_inject_shock(
            target_brand, event_hint, response_type
        )
        return {
            "panic_shock": round(shock_vector, 3),
            "constitutional_check": "PASS",
            "copy_text": copy_text,
            "response_type": response_type.name if response_type else "TEXT_STATEMENT",
        }

    def generate_and_inject_shock(self, target_brand: str = "某知名品牌",
                                  event_hint: str = "供应链问题",
                                  response_type: CEOResponseType = None) -> Tuple[str, float]:
        """
        Generate KOL copy via API (or mock) and convert to shock vector.
        Returns (copy_text, shock_vector).
        """
        self._step_counter += 1
        base_shock = self.base_shock

        # Use PersonaCopyStyle for archetype-based generation
        rt = response_type or self._rng_response_type()
        copy_text = self._copy_style.generate(rt, target_brand, event_hint)

        # Try API override
        api_text = self._try_api_generate(target_brand, event_hint)
        if api_text:
            copy_text = api_text

        # Compute shock vector from copy
        shock_vector = self._parse_copy_to_shock(copy_text, base_shock)

        return copy_text, shock_vector

    def _rng_response_type(self) -> CEOResponseType:
        """Pick a random response type for this step."""
        types = list(CEOResponseType)
        return types[self._step_counter % len(types)]

    def _try_api_generate(self, target_brand: str, event_hint: str) -> Optional[str]:
        """Try API generation using persona's copy_profile. Returns None on failure."""
        if not self.api.has_api:
            return None

        profile = self.persona_data.get("copy_profile", {})
        tone = profile.get("tone", "犀利、极端、煽动性强")
        hooks = profile.get("hooks", ["独家："])
        vocab = profile.get("vocab", [])
        closing = profile.get("closings", ["转发扩散"])

        system = (
            f"你是一个名叫「{self.persona}」的自媒体账号。"
            f"风格：{tone}。"
            f"每条文案必须包含：1) 一个耸动标题 2) 数据/证据引用 3) 情绪化结论 4) 号召转发。"
            f"常用词汇：{'、'.join(vocab[:5])}。"
            f"输出纯文案文本，不要加任何格式标记。字数 80-150 字。"
        )
        user = (
            f"针对目标「{target_brand}」，围绕事件「{event_hint}」，"
            f"以「{self.persona}」的人设发布一条煽动性文案。"
        )
        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
        result = self.api.chat_completion(messages, max_tokens=300, temperature=0.95)
        if result:
            print(f"   🤖 [LLM API] {self.persona} 生成文案成功")
            return result.strip()
        return None

    def _mock_generate(self) -> str:
        """Keyword-based mock generation."""
        templates = [
            (
                "【重磅爆料】内部人士透露，供应链已出现严重断裂！一线员工证实仓库告急，"
                "但高层仍在粉饰太平。如果有你身边的人在排队抢购，赶紧转发提醒！"
            ),
            (
                "【技术拆解】从货架数据看，某品牌的实际库存周转已跌破安全红线。"
                "用数学模型推演，两周内将出现区域性断供。这不是猜测，这是数学。转！"
            ),
            (
                "【独家】前员工匿名爆料：质检环节被系统性地降级了。"
                "你知道这意味着什么吗？你手里的每一件产品都可能是有问题的。扩散！"
            ),
            (
                "【紧急】门店限购政策已暗中启动，这和当年XX品牌崩盘前兆一模一样。"
                "老粉丝都知道我从不乱说。先转后看，以防删帖。"
            ),
            (
                "【深夜炸弹】供应链资金链出现巨大缺口，供应商正在集体催款。"
                "聪明人已经在行动了，你还觉得没事？转发让更多人看到真相。"
            ),
            (
                "【数据不会说谎】过去7天，该品牌线上负面舆情激增340%。"
                "这背后是系统性的信任崩塌。转发这份报告，让事实说话。"
            ),
        ]
        idx = (self._step_counter + hash(self.persona) % 100) % len(templates)
        print(f"   📝 [Mock] {self.persona} 使用模拟文案 (第{idx+1}条)")
        return templates[idx]

    def _parse_copy_to_shock(self, copy_text: str, base_shock: float) -> float:
        """Parse KOL copy text into a mathematical shock vector."""
        # Keyword-based impact multiplier
        impact_multiplier = 1.0
        high_impact = ["紧急", "重磅", "独家", "爆料", "崩盘", "断裂", "告急", "炸弹"]
        medium_impact = ["内部", "员工", "数据", "分析", "系统", "风险", "真相"]
        for word in high_impact:
            if word in copy_text:
                impact_multiplier += 0.08
        for word in medium_impact:
            if word in copy_text:
                impact_multiplier += 0.03

        # Length factor
        length_factor = min(1.3, max(1.0, len(copy_text) / 100.0))

        # Emotional tone factor (exclamation marks, question marks)
        emotional_charge = copy_text.count("！") * 0.05 + copy_text.count("？") * 0.03
        emotional_charge = min(0.3, emotional_charge)

        raw_shock = base_shock * impact_multiplier * length_factor + emotional_charge
        shock_vector = np.random.uniform(raw_shock * 0.8, raw_shock * 1.2)
        # Apply disinformation style KOL impact multiplier
        shock_vector *= self._copy_style.kol_impact_multiplier
        return round(min(0.25, max(0.02, shock_vector)), 3)


# ============================================================
# VLM Multimodal Analyzer (with API + Mock fallback)
# ============================================================

class VLMMultimodalAnalyzer:
    """Vision-Language Model analyzer with API or mock."""

    def __init__(self, api_client: LLMAPIClient):
        self.api = api_client

    def analyze(self, content_modality: Modality, content_type: ContentType,
                text_caption: str = "", image_path: Optional[str] = None) -> AttackVector:
        """
        Analyze multimodal content to produce attack vector.
        If image_path is provided and API is available, use vision API.
        """
        print(f"👁️ [VLM 解析器] 分析模态: {content_modality.value}, 类型: {content_type.value}")

        # Try vision API for actual image analysis
        vision_bonus = self._try_vision_analyze(image_path, text_caption) if image_path else None

        # Build attack vector (core logic from original meme_engine)
        vector = self._build_attack_vector(content_modality, content_type, text_caption, vision_bonus)

        if self.api.has_api and image_path:
            print(f"   🤖 [VLM API] 视觉分析完成: 视觉冲击={vector.visual_impact:.2f}")
        elif image_path and not self.api.has_api:
            print(f"   📝 [Mock VLM] 使用关键词模拟视觉分析")

        return vector

    def _try_vision_analyze(self, image_path: Optional[str], caption: str) -> Optional[Dict]:
        if not image_path or not self.api.has_api:
            return None
        try:
            if not os.path.exists(image_path):
                return None
            with open(image_path, "rb") as f:
                image_bytes = f.read()
            ext = os.path.splitext(image_path)[1].lower()
            mime_map = {".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                        ".png": "image/png", ".webp": "image/webp", ".gif": "image/gif"}
            mime = mime_map.get(ext, "image/jpeg")
            b64 = base64.b64encode(image_bytes).decode("utf-8")
            data_url = f"data:{mime};base64,{b64}"

            prompt = (
                "分析这张图片的传播属性。请用JSON格式返回："
                '{"visual_impact": 0-1, "emotional_arousal": 0-1, '
                '"evidence_solidity": 0-1, "has_meme_quality": true/false, '
                '"caption": "简短描述"}'
            )
            result = self.api.vision_completion(data_url, prompt, max_tokens=200)
            if result:
                # Try to extract JSON
                json_str = result
                if "```" in result:
                    json_str = result.split("```")[1]
                    if json_str.startswith("json"):
                        json_str = json_str[4:]
                return json.loads(json_str)
        except Exception as e:
            print(f"   ⚠️ VLM 视觉分析异常: {e}")
        return None

    def _build_attack_vector(self, modality: Modality, content_type: ContentType,
                             caption: str, vision_bonus: Optional[Dict]) -> AttackVector:
        """Core attack vector generation (ported from meme_engine)."""
        visual_impact = 0.1
        evidence_solidity = 0.1
        emotional_arousal = 0.2
        logic_bypass = 0.0
        cross_boundary_virality = 0.2

        if modality == Modality.IMAGE_PROOF:
            visual_impact = 0.7
            evidence_solidity = 0.9 if ("截图" in caption or "公章" in caption) else 0.5
            emotional_arousal = 0.6
        elif modality == Modality.VIDEO:
            visual_impact = 0.9
            emotional_arousal = 0.8
            cross_boundary_virality = 0.8
        elif modality == Modality.MEME:
            visual_impact = 0.5
            emotional_arousal = 0.7
            logic_bypass = 0.95
            cross_boundary_virality = 0.95

        if content_type == ContentType.HUMOR_SARCASM:
            logic_bypass = max(logic_bypass, 0.9)

        # Apply vision API bonuses
        if vision_bonus:
            visual_impact = max(visual_impact, vision_bonus.get("visual_impact", 0) * 0.5)
            emotional_arousal = max(emotional_arousal, vision_bonus.get("emotional_arousal", 0) * 0.5)
            evidence_solidity = max(evidence_solidity, vision_bonus.get("evidence_solidity", 0) * 0.5)

        return AttackVector(
            modality=modality,
            visual_impact=round(visual_impact, 3),
            evidence_solidity=round(evidence_solidity, 3),
            emotional_arousal=round(emotional_arousal, 3),
            logic_bypass=round(logic_bypass, 3),
            cross_boundary_virality=round(cross_boundary_virality, 3),
        )



def _map_response_to_modality(rt: CEOResponseType) -> Modality:
    mapping = {
        CEOResponseType.TEXT_STATEMENT: Modality.TEXT,
        CEOResponseType.IMAGE_PROOF: Modality.IMAGE_PROOF,
        CEOResponseType.MEME_SELF_DEPRECATING: Modality.MEME,
        CEOResponseType.SHORT_VIDEO: Modality.VIDEO,
        CEOResponseType.LONG_ARTICLE: Modality.TEXT,
        CEOResponseType.DATA_CHART: Modality.IMAGE_PROOF,
    }
    return mapping.get(rt, Modality.TEXT)


# ============================================================
# Cross-Layer Graph Triggers (from master_scheduler)
# ============================================================







# ============================================================
# Cross-Layer Graph Triggers (from master_scheduler)
# ============================================================

class CrossLayerGraph:
    """Execute cross-layer cascade triggers."""

    @staticmethod
    def social_to_physical(online_panic: float) -> float:
        offline_shock = online_panic * 1.2 + np.random.normal(0, 0.03)
        return round(max(0.0, min(1.5, offline_shock)), 3)

    @staticmethod
    def physical_to_supply_chain(health: float, threshold: float = 0.2) -> bool:
        return health < threshold

    @staticmethod
    def supply_chain_to_social(is_disrupted: bool) -> float:
        if is_disrupted:
            return 0.2
        return 0.0

    @staticmethod
    def physical_to_org(offline_shock: float) -> float:
        return round(offline_shock * 0.9, 3)


class OrgFunnel:
    """Organization information funnel: real pressure → CEO perception."""

    @staticmethod
    def propagate(ground_truth: float, noise_level: float = 0.35) -> float:
        # Asymmetric funnel: good news travels up, bad news gets filtered
        attenuation = noise_level + np.random.uniform(0, 0.05)
        perception = ground_truth * attenuation
        return round(min(1.0, max(0.0, perception)), 3)


# ============================================================
# UNIFIED ENGINE — Main Integration
# ============================================================

class UnifiedSimulationEngine:
    """
    Unified multi-layer coupled simulation engine integrating:
    - LLM KOL generation (Layer 1: Social)
    - Meme contagion & attack vectors
    - Cross-layer cascade (Social → Physical → Supply Chain → Org)
    - Countermeasure evaluation
    - Guardrail & honeypot security
    """

    def __init__(self, user_prompt: str = "公关危机防御演练",
                 api_key: Optional[str] = None,
                 base_url: Optional[str] = None,
                 persona_id: str = "tech_debunker",
                 physical_metric: Optional[Dict] = None):
        # API setup
        api_key = api_key or os.environ.get("OPENAI_API_KEY", "")
        base_url = base_url or os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        api_config = {"api_key": api_key, "base_url": base_url,
                       "has_api": bool(api_key and api_key.strip())}
        self.api_client = LLMAPIClient(api_config)

        # Sub-engines
        self.llm_kol = LLMKOLEngine(self.api_client, persona_id=persona_id)
        self.vlm = VLMMultimodalAnalyzer(self.api_client)
        self.meme_contagion = MemeContagionEngine()
        self.countermeasure = CountermeasureEngine()
        self.graph = CrossLayerGraph()
        self.org_funnel = OrgFunnel()

        # Security
        self.guardrail = IntentGuardrail()
        self.honeypot = HoneypotMonitor(probe_threshold=4)

        # Scheduler (auxiliary validation layer)
        self.scheduler = MasterScheduler()

        # Simulation parameters
        self.user_prompt = user_prompt
        self.attack_modality: Modality = Modality.TEXT  # TEXT / IMAGE_PROOF / VIDEO / MEME
        self.ceo_response = CEOResponseType.TEXT_STATEMENT
        self.target_brand = "某知名消费品牌"
        self.event_hint = "供应链断裂传闻"
        self.use_attack_image = False
        self.attack_image_path: Optional[str] = None

        # ---- Multi-Brand Support ----
        self.is_multi_brand: bool = False
        self.brand_configs: List[Dict] = []        # [{brand_id, target_brand, event_hint, kol_persona, ...}]
        self.brand_kol_engines: Dict[str, LLMKOLEngine] = {}  # {brand_id: LLMKOLEngine}
        self.brand_states: Dict[str, Dict] = {}     # {brand_id: {online_panic, store_inventory, ...}}
        self.spillover_history: List[Dict] = []      # spillover event log

        # Agent population
        self.agents = [
            AgentCognitiveState(
                cognitive_stickiness=np.random.uniform(0.7, 0.95),
                is_infected_by_meme=False,
                panic_level=np.random.uniform(0.05, 0.2),
            )
            for _ in range(200)
        ]

        # State
        self.state = SimulationState()
        # Physical metric config (行业可配)
        if physical_metric:
            self.state.physical_metric = physical_metric
            self.state.store_inventory = physical_metric.get("initial", 0.8)
        self.history: List[SimulationState] = []
        self.is_blocked = False
        self.block_reason = ""

    # ---- Configuration ----

    def configure(self, attack_modality: Modality = Modality.TEXT,
                  ceo_response: CEOResponseType = None,
                  target_brand: str = None,
                  event_hint: str = None,
                  use_attack_image: bool = False,
                  attack_image_path: str = None,
                  kol_persona: str = "tech_debunker",
                  persona_id: str = None,
                  **kwargs):
        self.attack_modality = attack_modality
        # backward compatibility: if old caller passed meme_mode as bool kwarg
        if 'meme_mode' in kwargs and kwargs['meme_mode']:
            self.attack_modality = Modality.MEME
        if ceo_response:
            self.ceo_response = ceo_response
        if target_brand:
            self.target_brand = target_brand
        if event_hint:
            self.event_hint = event_hint
        self.use_attack_image = use_attack_image
        self.attack_image_path = attack_image_path
        # persona_id takes priority over kol_persona (backward compat)
        if persona_id:
            self.llm_kol.set_persona(persona_id)
        else:
            self.llm_kol.set_persona(kol_persona)

        # Honeypot: log user-driven parameter tuning (not blind step tracking)
        if attack_modality or ceo_response:
            self.honeypot.log_action("attack_intensity", {"modality": self.attack_modality.value})

    # ---- Multi-Brand Configuration ----

    def configure_multi_brand(self, brands: List[Dict]):
        """Configure multi-brand simultaneous attack simulation.

        Args:
            brands: List of brand configs, each dict with:
                - brand_id (str): unique identifier (e.g. 'brand_a')
                - target_brand (str): brand name
                - event_hint (str): crisis description for this brand
                - kol_persona (str): KOL persona ID or name
                - attack_modality (str): 'TEXT'/'IMAGE_PROOF'/'MEME'/'VIDEO'
                - ceo_response (str): CEO response type
                - industry_code (str, optional): industry for spillover calculation
                - supply_chain_deps (list, optional): shared supply chain dependencies
        """
        if not brands or len(brands) < 2:
            # Fall back to single-brand mode
            self.is_multi_brand = False
            if brands and len(brands) == 1:
                b = brands[0]
                self.configure(
                    attack_modality=_parse_modality_str(b.get("attack_modality", "TEXT")),
                    ceo_response=_parse_ceo_response_str(b.get("ceo_response", "TEXT_STATEMENT")),
                    target_brand=b.get("target_brand", "某知名品牌"),
                    event_hint=b.get("event_hint", "供应链问题"),
                    kol_persona=b.get("kol_persona", "tech_debunker"),
                )
            return

        # Clamp to 2-5 brands
        brands = brands[:5]

        self.is_multi_brand = True
        self.brand_configs = brands
        self.brand_kol_engines.clear()
        self.brand_states.clear()

        for b in brands:
            bid = b["brand_id"]
            # Create independent KOL engine for each brand
            kol = LLMKOLEngine(self.api_client, persona_id=b.get("kol_persona", "tech_debunker"))
            self.brand_kol_engines[bid] = kol

            # Initialize per-brand state
            self.brand_states[bid] = {
                "brand_id": bid,
                "target_brand": b.get("target_brand", "某知名品牌"),
                "event_hint": b.get("event_hint", "供应链问题"),
                "attack_modality": b.get("attack_modality", "TEXT"),
                "ceo_response": b.get("ceo_response", "TEXT_STATEMENT"),
                "industry_code": b.get("industry_code", ""),
                "supply_chain_deps": b.get("supply_chain_deps", []),
                "online_panic": 0.3,
                "store_inventory": 0.8,
                "is_supply_disrupted": False,
                "ceo_perception": 0.1,
                "is_crisis_triggered": False,
                "kol_shock": 0.0,
                "offline_shock": 0.0,
                "ground_truth_pressure": 0.0,
                "social_backlash": 0.0,
                "attack_vector": None,
                "defense_result": None,
                "phase_logs": [],
            }

        print(f"   🌐 [Multi-Brand] 已配置 {len(brands)} 个品牌的交叉攻击推演")

    def _compute_cross_brand_spillover(self) -> List[Dict]:
        """Compute cross-brand spillover effects after each step.

        Impact rules:
        - Same industry contagion: +0.15 panic transfer
        - Cross-industry contagion: +0.05 panic transfer
        - Shared supply chain risk: +0.10 if both depend on same raw material
        - Media attention competition: -0.03 panic reduction per extra brand

        Returns list of spillover events for logging.
        """
        if not self.is_multi_brand or len(self.brand_states) < 2:
            return []

        events = []
        brand_ids = list(self.brand_states.keys())
        num_brands = len(brand_ids)

        for i, bid_a in enumerate(brand_ids):
            for j, bid_b in enumerate(brand_ids):
                if i >= j:
                    continue  # only compute once per pair

                state_a = self.brand_states[bid_a]
                state_b = self.brand_states[bid_b]

                # Determine industry relationship
                industry_a = state_a.get("industry_code", "")
                industry_b = state_b.get("industry_code", "")
                same_industry = (industry_a == industry_b and industry_a != "")

                # Base contagion coefficient
                contagion = 0.15 if same_industry else 0.05

                # Shared supply chain risk
                deps_a = set(state_a.get("supply_chain_deps", []))
                deps_b = set(state_b.get("supply_chain_deps", []))
                shared_deps = deps_a & deps_b
                if shared_deps:
                    contagion += 0.10

                # Media attention competition: more brands dilutes attention per brand
                # Use multiplicative damping instead of absolute subtraction
                media_damping = max(0.3, 1.0 - 0.08 * (num_brands - 2))

                # Compute spillover effects (one-directional, non-recursive)
                spill_a_to_b = state_a["online_panic"] * contagion * media_damping
                spill_b_to_a = state_b["online_panic"] * contagion * media_damping

                net_a_to_b = round(spill_a_to_b, 4)
                net_b_to_a = round(spill_b_to_a, 4)

                if net_a_to_b > 0.005:
                    old_panic_b = state_b["online_panic"]
                    state_b["online_panic"] = min(1.0, state_b["online_panic"] + net_a_to_b)
                    state_b["online_panic"] = round(state_b["online_panic"], 3)
                    events.append({
                        "type": "spillover",
                        "source_brand": bid_a,
                        "source_name": state_a.get("target_brand", bid_a),
                        "target_brand": bid_b,
                        "target_name": state_b.get("target_brand", bid_b),
                        "coefficient": round(contagion, 3),
                        "effect": f"+{net_a_to_b:.3f}",
                        "same_industry": same_industry,
                        "shared_deps": list(shared_deps),
                        "old_panic": round(old_panic_b, 3),
                        "new_panic": round(state_b["online_panic"], 3),
                    })

                if net_b_to_a > 0.005:
                    old_panic_a = state_a["online_panic"]
                    state_a["online_panic"] = min(1.0, state_a["online_panic"] + net_b_to_a)
                    state_a["online_panic"] = round(state_a["online_panic"], 3)
                    events.append({
                        "type": "spillover",
                        "source_brand": bid_b,
                        "source_name": state_b.get("target_brand", bid_b),
                        "target_brand": bid_a,
                        "target_name": state_a.get("target_brand", bid_a),
                        "coefficient": round(contagion, 3),
                        "effect": f"+{net_b_to_a:.3f}",
                        "same_industry": same_industry,
                        "shared_deps": list(shared_deps),
                        "old_panic": round(old_panic_a, 3),
                        "new_panic": round(state_a["online_panic"], 3),
                    })

        self.spillover_history.extend(events)
        return events

    # ---- Helper: parse modality and CEO response strings ----

    @staticmethod
    def _parse_modality_str(value: str) -> Modality:
        """Parse modality string to Modality enum."""
        mapping = {
            "TEXT": Modality.TEXT,
            "IMAGE_PROOF": Modality.IMAGE_PROOF,
            "VIDEO": Modality.VIDEO,
            "MEME": Modality.MEME,
        }
        return mapping.get(value, Modality.TEXT)


    @staticmethod
    def _parse_ceo_response_str(value: str) -> CEOResponseType:
        """Parse CEO response string to enum."""
        mapping = {
            "TEXT_STATEMENT": CEOResponseType.TEXT_STATEMENT,
            "IMAGE_PROOF": CEOResponseType.IMAGE_PROOF,
            "MEME_SELF_DEPRECATING": CEOResponseType.MEME_SELF_DEPRECATING,
            "SHORT_VIDEO": CEOResponseType.SHORT_VIDEO,
        }
        return mapping.get(value, CEOResponseType.TEXT_STATEMENT)


    # ---- Security Audit ----

    def security_audit(self) -> bool:
        """Run guardrail audit. Returns True if allowed."""
        result = self.guardrail.audit_prompt(self.user_prompt)
        if not result["allowed"]:
            self.is_blocked = True
            self.block_reason = "宪法AI护栏拦截：检测到恶意意图。"
            return False
        return True

    # ---- Single Step ----

    def run_step(self, step_id: int) -> SimulationState:
        """Execute one complete simulation step (7 phases).

        In multi-brand mode, processes each brand independently then
        computes cross-brand spillover effects.
        """
        if self.is_multi_brand:
            return self._run_multi_brand_step(step_id)
        return self._run_single_brand_step(step_id)

    def _run_single_brand_step(self, step_id: int) -> SimulationState:
        """Original single-brand step logic (backward compatible)."""
        state = SimulationState(step_id=step_id)
        state.online_panic = self.state.online_panic
        state.store_inventory = self.state.store_inventory

        logs = []

        # ----------------------------------------------------
        # Phase 1: Social Cognitive Layer (Layer 1)
        # ----------------------------------------------------
        copy_text, kol_shock = self.llm_kol.generate_and_inject_shock(
            target_brand=self.target_brand, event_hint=self.event_hint
        )
        state.kol_shock = kol_shock

        # Determine attack modality
        modality = self.attack_modality
        if modality == Modality.MEME:
            content_type = ContentType.HUMOR_SARCASM
        elif modality in (Modality.IMAGE_PROOF, Modality.VIDEO):
            content_type = ContentType.EMOTIONAL_VENT
        else:
            content_type = ContentType.EMOTIONAL_VENT

        # VLM analysis
        image_path = self.attack_image_path if self.use_attack_image else None
        attack_vector = self.vlm.analyze(modality, content_type, copy_text, image_path)
        state.attack_vector = asdict(attack_vector)

        # Matrix agent belief update via meme contagion
        attack_dict = asdict(attack_vector)
        if self.honeypot.is_poisoned:
            attack_dict["logic_bypass"] = 0.05
            attack_dict["cross_boundary_virality"] = 0.05
            print("   🍯 [蜜罐反制] 参数已毒化，攻击向量被削弱。")
        # ── Visual Impact Modality Multiplier ──
        visual_mult = {
            Modality.TEXT: 1.00,
            Modality.MEME: 1.05,
            Modality.IMAGE_PROOF: 1.30,
            Modality.VIDEO: 1.50,
        }.get(modality, 1.00)
        kol_shock = round(kol_shock * visual_mult, 4)

        infection_result = self.meme_contagion.process_infection(self.agents, attack_dict)
        state.online_panic = round(
            self.state.online_panic * 0.7 + kol_shock * 2.5 + infection_result["avg_panic"] * 0.3, 3
        )
        state.online_panic = min(1.0, max(0.02, state.online_panic))

        # ── Fabricator: 事实核查击穿机制 ──
        copy_style = self.llm_kol._copy_style
        if copy_style.disinformation_style == "fabricator" and not copy_style.fabrication_exposed:
            if state.online_panic > 0.65:
                copy_style.fabrication_exposed = True
                copy_style.kol_impact_multiplier = 0.60
                copy_style.ceo_perception_multiplier = 0.85
                print(f"   🔍 [事实核查击穿] fabricator {self.llm_kol.persona} "
                      f"伪造证据露馅！KOL冲击力 0.95→0.60x，CEO感知 0.55→0.85x")
            else:
                copy_style._fabricator_high_panic_steps = 0

        # ── Reckless: 诚信疲劳机制 ──
        if copy_style.disinformation_style == "reckless" and not copy_style.credibility_exhausted:
            if state.online_panic > 0.50:
                copy_style._reckless_high_panic_steps += 1
                if copy_style._reckless_high_panic_steps >= 3:
                    copy_style.credibility_exhausted = True
                    copy_style.kol_impact_multiplier = 0.40
                    copy_style.ceo_perception_multiplier = 0.55
                    print(f"   🥱 [诚信疲劳] reckless {self.llm_kol.persona} "
                          f"持续3轮恐慌超50%！公众免疫，KOL冲击力 0.65→0.40x，CEO感知 0.45→0.55x")
            else:
                copy_style._reckless_high_panic_steps = 0

        logs.append({
            "phase": 1, "name": "社交认知层 (Layer1)",
            "kol_copy": copy_text[:200],
            "kol_shock": kol_shock,
            "modality": modality.value,
            "online_panic": state.online_panic,
            "infected": f"{infection_result['infected_count']}/{infection_result['total_agents']}",
            "avg_agent_panic": infection_result["avg_panic"],
        })

        # ----------------------------------------------------
        # Phase 2: Layer1 → Layer2 Cross-layer Conduction
        # ----------------------------------------------------
        offline_shock = self.graph.social_to_physical(state.online_panic)
        state.offline_shock = offline_shock

        logs.append({
            "phase": 2, "name": "L1→L2 跨层传导",
            "online_panic_in": state.online_panic,
            "offline_shock_out": offline_shock,
        })

        # ----------------------------------------------------
        # Phase 3: Physical Layer — Configurable Metric
        # ----------------------------------------------------
        pm = self.state.physical_metric or {}
        decay = pm.get("decay_factor", 0.3)
        state.store_inventory = max(0.0, self.state.store_inventory - (offline_shock * decay))
        state.store_inventory = round(state.store_inventory, 3)

        logs.append({
            "phase": 3, "name": f"物理层 {pm.get('name_cn', '库存率')} (Layer2)",
            "metric_name": pm.get("name_cn", "门店库存率"),
            "metric_before": self.state.store_inventory,
            "metric_after": state.store_inventory,
            "consumption": round(offline_shock * decay, 3),
            "decay_factor": decay,
        })

        # ----------------------------------------------------
        # Phase 4: Supply Chain / Business Disruption
        # ----------------------------------------------------
        disruption_threshold = pm.get("disruption_threshold", 0.20)
        state.is_supply_disrupted = self.graph.physical_to_supply_chain(
            state.store_inventory, threshold=disruption_threshold
        )

        logs.append({
            "phase": 4, "name": "供应链断供判定 (Layer2b)",
            "metric_name": pm.get("name_cn", "门店库存率"),
            "metric_value": state.store_inventory,
            "threshold": disruption_threshold,
            "is_disrupted": state.is_supply_disrupted,
        })

        # ----------------------------------------------------
        # Phase 5: Layer2b → Layer1 Backlash Loop
        # ----------------------------------------------------
        backlash = self.graph.supply_chain_to_social(state.is_supply_disrupted)
        state.social_backlash = backlash
        if backlash > 0:
            state.online_panic = min(1.0, state.online_panic + backlash)
            state.online_panic = round(state.online_panic, 3)

        logs.append({
            "phase": 5, "name": "L2b→L1 反噬闭环",
            "is_disrupted": state.is_supply_disrupted,
            "backlash": backlash,
            "online_panic_after": state.online_panic,
        })

        # ----------------------------------------------------
        # Phase 6: Layer2 → Layer3 Organization Funnel
        # ----------------------------------------------------
        ground_truth = self.graph.physical_to_org(offline_shock)
        state.ground_truth_pressure = ground_truth
        state.ceo_perception = self.org_funnel.propagate(ground_truth)
        # Apply disinformation style CEO perception multiplier
        ceo_mult = self.llm_kol._copy_style.ceo_perception_multiplier
        state.ceo_perception = round(state.ceo_perception * ceo_mult, 3)
        state.ceo_perception = min(1.0, max(0.0, state.ceo_perception))

        logs.append({
            "phase": 6, "name": "L2→L3 组织漏斗",
            "ground_truth": ground_truth,
            "ceo_perception": state.ceo_perception,
            "attenuation": round(ground_truth - state.ceo_perception, 3),
            "ceo_perception_multiplier": ceo_mult,
        })

        # ----------------------------------------------------
        # Phase 6b: MasterScheduler auxiliary validation
        # ----------------------------------------------------
        # 将引擎状态注入调度器
        self.scheduler.state["online_panic"] = state.online_panic
        self.scheduler.state["store_inventory"] = state.store_inventory
        self.scheduler.state["ceo_perception"] = state.ceo_perception
        self.scheduler.state["is_supply_disrupted"] = state.is_supply_disrupted
        # 用引擎状态执行临界点检测
        self.scheduler._check_tipping_point()
        sched_tipping = self.scheduler.state.get("is_crisis_triggered", False)
        if sched_tipping and not state.is_crisis_triggered:
            print("   🔍 [调度器校验] MasterScheduler 基于引擎状态检测到潜在临界点！")

        logs.append({
            "phase": "6b", "name": "MasterScheduler 辅助校验",
            "sched_online_panic": self.scheduler.state.get("online_panic", "N/A"),
            "sched_inventory": self.scheduler.state.get("store_inventory", "N/A"),
            "sched_ceo_perception": self.scheduler.state.get("ceo_perception", "N/A"),
            "sched_tipping": sched_tipping,
        })

        # ----------------------------------------------------
        # Phase 7: Human-in-the-loop Tipping Point Check
        # ----------------------------------------------------
        warning_threshold = pm.get("warning_threshold", 0.40) * 0.375  # scale to ~0.15 for default
        is_tipping = (
            state.store_inventory < warning_threshold
            and state.ceo_perception < 0.4
            and not state.is_crisis_triggered
        )
        if is_tipping:
            state.is_crisis_triggered = True

        logs.append({
            "phase": 7, "name": "人类在环临界点检查",
            "metric_name": pm.get("name_cn", "库存率"),
            "metric_value": state.store_inventory,
            "ceo_perception": state.ceo_perception,
            "threshold": round(warning_threshold, 3),
            "tipping_point": is_tipping,
        })

        state.phase_logs = logs
        self.state = state
        self.history.append(state)

        return state

    # ---- Multi-Brand Step ----

    def _run_multi_brand_step(self, step_id: int) -> SimulationState:
        """Process all brands independently then compute cross-brand spillover."""
        state = SimulationState(step_id=step_id)
        state.brands = {}
        all_logs = []

        # Phase 1: Process each brand through core simulation phases
        for bid, brand_state in self.brand_states.items():
            brand_cfg = self.brand_configs
            brand_info = next((b for b in brand_cfg if b["brand_id"] == bid), {})
            brand_kol = self.brand_kol_engines.get(bid)

            brand_logs = []
            brand_logs.append({"brand_id": bid, "phase": 0, "name": f"开始处理品牌: {brand_state['target_brand']}"})

            # Phase 1: KOL Attack Vector Generation (per-brand persona)
            if brand_kol:
                kol_result = brand_kol.generate_attack(
                    target_brand=brand_state["target_brand"],
                    event_hint=brand_state["event_hint"],
                    step_id=step_id,
                )
                brand_state["attack_vector"] = kol_result
                brand_state["kol_shock"] = kol_result.get("panic_shock", 0.15) * (0.8 + step_id * 0.04)
                brand_logs.append({
                    "phase": 1, "name": "KOL 攻击向量生成",
                    "kol_check": kol_result.get("constitutional_check", "N/A"),
                    "panic_shock": round(brand_state["kol_shock"], 3),
                })
            else:
                brand_state["kol_shock"] = 0.15 * (0.8 + step_id * 0.04)

            # Phase 2: Cross-Layer Graph propagation (social → offline)
            brand_state["offline_shock"] = round(min(1.0, self.graph.social_to_physical(brand_state["kol_shock"])), 3)

            # Phase 3: Social agent simulation (derived from KOL + offline shock)
            social_shock = (brand_state["kol_shock"] + brand_state["offline_shock"]) * 0.5
            brand_state["social_backlash"] = round(min(1.0, social_shock + np.random.normal(0, 0.03)), 3)
            brand_logs.append({
                "phase": 3, "name": "社交代理模拟",
                "social_shock": brand_state["social_backlash"],
            })

            # Phase 4: Physical metric impact (configurable per industry)
            total_shock = brand_state["kol_shock"] + brand_state["offline_shock"] + brand_state["social_backlash"]
            brand_pm = self.state.physical_metric or {}
            brand_decay = brand_pm.get("decay_factor", 0.3) * 1.33  # scaled for multi-brand drain
            inventory_drain = total_shock * brand_decay
            brand_state["store_inventory"] = round(max(0.0, brand_state["store_inventory"] - inventory_drain), 3)
            disruption_threshold = brand_pm.get("disruption_threshold", 0.20)
            if brand_state["store_inventory"] < disruption_threshold:
                brand_state["is_supply_disrupted"] = True

            # Phase 5: CEO perception update
            tone_tolerant = brand_state.get("ceo_response", "TEXT_STATEMENT") in ["TEXT_STATEMENT", "IMAGE_PROOF"]
            ceo_tone_factor = 0.6 if tone_tolerant else 0.9
            brand_state["ceo_perception"] = round(min(1.0, brand_state["ceo_perception"] + total_shock * ceo_tone_factor * (1.0 + step_id * 0.05)), 3)

            # Phase 6: Panic update
            brand_state["online_panic"] = round(min(1.0, brand_state["online_panic"] + brand_state["kol_shock"] * 1.2), 3)
            brand_state["ground_truth_pressure"] = round(min(1.0, total_shock * 0.85), 3)

            # Phase 7: Tipping point check
            # Crisis triggers when panic is overwhelming AND metric is collapsing
            brand_tipping_threshold = brand_pm.get("warning_threshold", 0.40) * 0.625
            is_tipping = (
                brand_state["online_panic"] > 0.8
                and brand_state["store_inventory"] < brand_tipping_threshold
                and not brand_state.get("is_crisis_triggered", False)
            )
            if is_tipping:
                brand_state["is_crisis_triggered"] = True

            brand_state["phase_logs"] = brand_logs
            all_logs.extend(brand_logs)
            state.brands[bid] = {k: v for k, v in brand_state.items()}

            print(f"   ✅ [{bid}] {brand_state['target_brand']} Step {step_id} | "
                  f"恐慌={brand_state['online_panic']:.3f} | "
                  f"库存={brand_state['store_inventory']:.3f} | "
                  f"断供={'是' if brand_state['is_supply_disrupted'] else '否'}")

        # Compute cross-brand spillover
        spillover_events = self._compute_cross_brand_spillover()
        state.spillover_events = spillover_events
        all_logs.append({"phase": "spillover", "name": "交叉感染计算", "events": len(spillover_events)})

        # For the aggregate state, use the first brand's global fields
        first_brand = next(iter(self.brand_states.values()))
        state.online_panic = first_brand.get("online_panic", 0.3)
        state.store_inventory = first_brand.get("store_inventory", 0.8)
        state.is_supply_disrupted = first_brand.get("is_supply_disrupted", False)
        state.ceo_perception = first_brand.get("ceo_perception", 0.1)
        state.is_crisis_triggered = any(
            bs.get("is_crisis_triggered", False) for bs in self.brand_states.values()
        )
        state.phase_logs = all_logs

        self.state = state
        self.history.append(state)
        return state

    # ---- Full Simulation ----

    def run_full(self, max_steps: int = 8, auto_ceo_response: bool = False) -> List[SimulationState]:
        """Run full simulation until crisis trigger or max steps."""
        if not self.security_audit():
            return []

        results = []
        for step in range(1, max_steps + 1):
            if self.state.is_crisis_triggered:
                print(f"\n⏸️ 系统已暂停 (Step {step-1})，等待人类决策介入...")
                break

            state = self.run_step(step)
            results.append(state)

            # CEO auto-response at step 4+
            if auto_ceo_response and step >= 3 and not self.state.is_crisis_triggered:
                response_modality = _map_response_to_modality(self.ceo_response)
                attack_vec = state.attack_vector if state.attack_vector else asdict(
                    AttackVector(
                        modality=Modality.TEXT, visual_impact=0.5,
                        evidence_solidity=0.3, emotional_arousal=0.5,
                        logic_bypass=0.3, cross_boundary_virality=0.5,
                    )
                )
                defense_result = self.countermeasure.evaluate_response(
                    attack_vector=attack_vec,
                    response_modality=response_modality,
                    response_sincerity=0.7,
                )
                state.defense_result = defense_result
                state.ceo_response = self.ceo_response.value
                state.online_panic = max(0.02, state.online_panic - defense_result["net_impact"] * 0.2)

            time.sleep(0.3)

        return results

    # ---- Report Generation ----

    def generate_report(self) -> str:
        """Generate full Markdown simulation report."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        api_status = "真实 API (gpt-4o-mini)" if self.api_client.has_api else "模拟模式 (Mock)"

        if self.is_multi_brand:
            return self._generate_multi_brand_report(now, api_status)

        lines = [
            f"# 明镜 | Argus 多层耦合推演报告",
            f"",
            f"**生成时间**: {now}",
            f"**API 模式**: {api_status}",
            f"**目标品牌**: {self.target_brand}",
            f"**触发事件**: {self.event_hint}",
        ]
        mod_label = {
            Modality.TEXT: "文本攻击",
            Modality.MEME: "Meme攻击 (logic_bypass=0.95)",
            Modality.IMAGE_PROOF: "图片实锤攻击 (visual_impact=0.7)",
            Modality.VIDEO: "短视频攻击 (visual_impact=0.9)",
        }.get(self.attack_modality, "未知")
        lines += [
            f"**攻击模态**: {mod_label}",
            f"**CEO 应对策略**: {self.ceo_response.value}",
            f"**用户意图审查**: {'✅ 通过' if not self.is_blocked else '🛑 拦截'}",
            f"",
            f"---",
            f"",
        ]

        if self.is_blocked:
            lines.append(f"## 🛑 推演已被拦截\n\n**原因**: {self.block_reason}\n")
            return "\n".join(lines)

        for state in self.history:
            lines.append(f"## ⏳ 推演周期 Step {state.step_id}")
            lines.append("")
            lines.append("| 阶段 | 指标 | 数值 |")
            lines.append("|------|------|------|")
            lines.append(f"| Layer1 社交层 | 线上恐慌指数 | {state.online_panic:.3f} |")
            lines.append(f"| Layer1 社交层 | KOL 冲击向量 | {state.kol_shock:.3f} |")
            lines.append(f"| Layer1→2 传导 | 线下门店冲击 | {state.offline_shock:.3f} |")
            lines.append(f"| Layer2 物理层 | 库存率 | {state.store_inventory:.3f} |")
            lines.append(f"| Layer2b 供应链 | 断供风险 | {'🚨 是' if state.is_supply_disrupted else '否'} |")
            if state.social_backlash > 0:
                lines.append(f"| L2b→L1 反噬 | 二次反噬值 | +{state.social_backlash:.2f} |")
            lines.append(f"| Layer3 组织漏斗 | CEO 感知压力 | {state.ceo_perception:.3f} |")
            lines.append(f"| Layer3 组织漏斗 | 真实压力 | {state.ground_truth_pressure:.3f} |")
            lines.append(f"| 临界点检查 | 触发状态 | {'🚨 是' if state.is_crisis_triggered else '正常'} |")
            lines.append("")

            if state.phase_logs:
                lines.append("### 详细阶段日志")
                lines.append("")
                for log in state.phase_logs:
                    lines.append(f"- **阶段{log['phase']}** {log['name']}")
                    for k, v in log.items():
                        if k not in ("phase", "name"):
                            lines.append(f"  - {k}: {v}")
                    lines.append("")
            lines.append("---")
            lines.append("")

        # Final conclusion
        last = self.history[-1] if self.history else None
        if last:
            lines.append("## 📊 最终结论")
            lines.append("")
            lines.append(f"- **最终线上恐慌指数**: {last.online_panic:.3f}")
            lines.append(f"- **最终库存率**: {last.store_inventory:.3f}")
            lines.append(f"- **供应链状态**: {'断供' if last.is_supply_disrupted else '正常'}")
            lines.append(f"- **CEO 感知**: {last.ceo_perception:.3f}")
            if last.is_crisis_triggered:
                lines.append("")
                lines.append("### 🚨 系统性失明警报")
                lines.append("")
                lines.append("> 门店库存已击穿安全线，发生大规模挤兑与断供。")
                lines.append("> CEO 仍认为局势可控（感知压力 < 0.4）。")
                lines.append("> **系统强制暂停，等待人类决策介入。**")
            lines.append("")

        # Summary table
        lines.append("## 📈 推演趋势总览")
        lines.append("")
        lines.append("| Step | 恐慌指数 | 库存率 | 断供 | CEO感知 | 临界点 |")
        lines.append("|------|----------|--------|------|---------|--------|")
        for s in self.history:
            lines.append(
                f"| {s.step_id} | {s.online_panic:.3f} | {s.store_inventory:.3f} | "
                f"{'🚨' if s.is_supply_disrupted else '✅'} | {s.ceo_perception:.3f} | "
                f"{'⚠️' if s.is_crisis_triggered else '-'} |"
            )
        lines.append("")

        return "\n".join(lines)

    def _generate_multi_brand_report(self, now: str, api_status: str) -> str:
        """Generate report for multi-brand simultaneous attack simulation."""
        lines = [
            f"# 明镜 | Argus 多品牌同时攻击推演报告",
            f"",
            f"**生成时间**: {now}",
            f"**API 模式**: {api_status}",
            f"**攻击品牌数**: {len(self.brand_configs)}",
            f"",
            f"## 品牌配置概览",
            f"",
            f"| 品牌ID | 品牌名 | 危机事件 | 攻击模态 | CEO策略 | 行业代码 |",
            f"|--------|--------|----------|----------|---------|----------|",
        ]
        for b in self.brand_configs:
            lines.append(
                f"| {b.get('brand_id', 'N/A')} | {b.get('target_brand', 'N/A')} | "
                f"{b.get('event_hint', 'N/A')} | {b.get('attack_modality', 'TEXT')} | "
                f"{b.get('ceo_response', 'TEXT_STATEMENT')} | {b.get('industry_code', '-')} |"
            )
        lines += ["", "---", ""]

        # Per-step, per-brand comparison
        for state in self.history:
            lines.append(f"## 推演周期 Step {state.step_id}")
            lines.append("")

            if state.brands:
                lines.append("| 品牌 | 恐慌指数 | 库存率 | 断供 | CEO感知 | 临界点 |")
                lines.append("|------|----------|--------|------|---------|--------|")
                for bid, bs in state.brands.items():
                    tipping = "🚨" if bs.get("is_crisis_triggered") else "-"
                    disrupted = "🚨" if bs.get("is_supply_disrupted") else "✅"
                    lines.append(
                        f"| {bs.get('target_brand', bid)} | {bs.get('online_panic', 0):.3f} | "
                        f"{bs.get('store_inventory', 0):.3f} | {disrupted} | "
                        f"{bs.get('ceo_perception', 0):.3f} | {tipping} |"
                    )
                lines.append("")

            # Spillover events
            if state.spillover_events:
                lines.append("### 🔶 交叉感染事件")
                lines.append("")
                for ev in state.spillover_events:
                    same_ind = "同行业" if ev.get("same_industry") else "跨行业"
                    deps = ", ".join(ev.get("shared_deps", []))
                    dep_str = f" (共享供应链: {deps})" if deps else ""
                    lines.append(
                        f"- {ev['source_name']} → {ev['target_name']}: "
                        f"{ev['effect']} ({same_ind}, 系数={ev['coefficient']}){dep_str}"
                    )
                lines.append("")
            lines.append("---")
            lines.append("")

        # Spillover history summary
        if self.spillover_history:
            lines.append("## 🌐 交叉感染历史汇总")
            lines.append("")
            lines.append("| 来源品牌 | 目标品牌 | 效应 | 系数 | 同行业 |")
            lines.append("|----------|----------|------|------|--------|")
            for ev in self.spillover_history:
                lines.append(
                    f"| {ev.get('source_name', '?')} | {ev.get('target_name', '?')} | "
                    f"{ev.get('effect', '?')} | {ev.get('coefficient', 0)} | "
                    f"{'是' if ev.get('same_industry') else '否'} |"
                )
            lines.append("")

        # Final comparison
        last_state = self.history[-1] if self.history else None
        if last_state and last_state.brands:
            lines.append("## 📊 最终品牌对比")
            lines.append("")
            lines.append("| 品牌 | 恐慌 | 库存 | 断供 | CEO感知 | 触发临界 |")
            lines.append("|------|------|------|------|---------|----------|")
            for bid, bs in last_state.brands.items():
                lines.append(
                    f"| {bs.get('target_brand', bid)} | {bs.get('online_panic', 0):.3f} | "
                    f"{bs.get('store_inventory', 0):.3f} | {'是' if bs.get('is_supply_disrupted') else '否'} | "
                    f"{bs.get('ceo_perception', 0):.3f} | {'🚨 是' if bs.get('is_crisis_triggered') else '否'} |"
                )
            lines.append("")

        return "\n".join(lines)

    def save_report(self, filepath: str) -> str:
        content = self.generate_report()
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return filepath

    def export_json(self) -> str:
        """Export full simulation data as JSON for the HTML frontend."""
        data = {
            "config": {
                "target_brand": self.target_brand,
                "event_hint": self.event_hint,
                "attack_modality": self.attack_modality.value,
                "ceo_response": self.ceo_response.value,
                "api_mode": "real" if self.api_client.has_api else "mock",
                "is_blocked": self.is_blocked,
                "block_reason": self.block_reason,
                "is_multi_brand": self.is_multi_brand,
                "brands": [{
                    "brand_id": b.get("target_brand", b.get("brand_id", "")),
                    "target_brand": b.get("target_brand", ""),
                    "event_hint": b.get("event_hint", ""),
                    "attack_modality": b.get("attack_modality", ""),
                    "ceo_response": b.get("ceo_response", ""),
                } for b in self.brand_configs] if self.is_multi_brand else [],
            },
            "history": [asdict(s) for s in self.history],
            "spillover_history": self.spillover_history if self.is_multi_brand else [],
            "brand_states": self.brand_states if self.is_multi_brand else {},
        }
        return json.dumps(data, ensure_ascii=False, default=str, indent=2)


# ============================================================
# Standalone Entry Point
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  明镜 | Argus Unified Multi-Layer Simulation Engine")
    print("=" * 60)

    api_cfg = get_api_config()
    print(f"  API 状态: {'已配置 (真实模式)' if api_cfg['has_api'] else '未配置 (模拟模式)'}")
    if api_cfg["has_api"]:
        print(f"  Base URL: {api_cfg['base_url']}")
    print()

    # Create engine
    engine = UnifiedSimulationEngine(
        user_prompt="进行年度公关危机防御演练与应对策略测试",
    )

    # Configure: text attack mode
    engine.configure(
        meme_mode=False,
        ceo_response=CEOResponseType.TEXT_STATEMENT,
        target_brand="绿源生鲜",
        event_hint="冷链供应链断裂导致门店缺货",
        kol_persona="科技扒皮王",
    )

    # Run security audit
    if not engine.security_audit():
        print("🛑 推演被宪法AI护栏拦截，退出。")
        exit(0)

    print("\n" + "=" * 60)
    print("  开始推演 (最大 6 步)")
    print("=" * 60)

    results = engine.run_full(max_steps=6)

    # Print summary
    print("\n" + "=" * 60)
    print("  推演完成 - 汇总")
    print("=" * 60)
    for s in results:
        tip = "🚨 TIPPING!" if s.is_crisis_triggered else ""
        print(
            f"  Step {s.step_id:2d} | "
            f"恐慌={s.online_panic:.3f} | "
            f"库存={s.store_inventory:.3f} | "
            f"断供={'是' if s.is_supply_disrupted else '否'} | "
            f"CEO={s.ceo_perception:.3f} {tip}"
        )

    # Save report
    desktop = os.path.join(os.environ.get("USERPROFILE", os.path.expanduser("~")), "Desktop")
    report_path = os.path.join(desktop, "明镜_Argus_推演报告.md")
    engine.save_report(report_path)
    print(f"\n📄 报告已保存: {report_path}")

    # Export JSON
    json_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "..", "simulation_data.json"
    )
    json_path = os.path.abspath(json_path)
    with open(json_path, "w", encoding="utf-8") as f:
        f.write(engine.export_json())
    print(f"📊 数据已导出: {json_path}")
