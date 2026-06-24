#!/usr/bin/env python3
"""
Dynamic Legal Reference Engine (明镜 | Argus)
根据危机事件的行业和类型，自动匹配相关法律并通过检索获取具体条款，
嵌入 legal_compliance 风格人设的对话生成中。
"""

import re
import random
import urllib.request
import urllib.parse
import urllib.error
from typing import List, Dict, Optional

# ============================================================
# 1.1 行业-法律映射表
# ============================================================

INDUSTRY_LAW_MAP: Dict[str, List[Dict]] = {
    # ---- 通用法律（所有行业都可能触发） ----
    "universal": [
        {
            "law": "中华人民共和国民法典",
            "abbr": "民法典",
            "key_articles": [
                "第7条 诚信原则",
                "第120条 侵权责任",
                "第179条 民事责任承担方式",
                "第577条 违约责任",
                "第1165条 过错责任原则",
            ],
        },
        {
            "law": "中华人民共和国消费者权益保护法",
            "abbr": "消保法",
            "key_articles": [
                "第8条 知情权",
                "第20条 真实信息义务",
                "第23条 质量保证",
                "第40条 赔偿责任",
                "第55条 欺诈三倍赔偿",
            ],
        },
    ],

    # ---- 食品相关 (C14) ----
    "C14": [
        {
            "law": "中华人民共和国食品安全法",
            "abbr": "食安法",
            "key_articles": [
                "第34条 禁止生产经营的食品",
                "第71条 标签说明书要求",
                "第124条 违法生产经营处罚",
                "第148条 惩罚性赔偿",
            ],
        },
    ],

    # ---- 医药 (C27) ----
    "C27": [
        {
            "law": "中华人民共和国药品管理法",
            "abbr": "药品管理法",
            "key_articles": [
                "第98条 假药劣药认定",
                "第116条 生产销售假药处罚",
                "第117条 生产销售劣药处罚",
                "第144条 惩罚性赔偿",
            ],
        },
    ],

    # ---- 广告/宣传（通用匹配规则 *） ----
    "*": [
        {
            "law": "中华人民共和国广告法",
            "abbr": "广告法",
            "key_articles": [
                "第4条 广告真实性原则",
                "第9条 禁止性内容",
                "第28条 虚假广告认定",
                "第55条 虚假广告处罚",
                "第56条 虚假广告民事责任",
            ],
        },
        {
            "law": "中华人民共和国反不正当竞争法",
            "abbr": "反不正当竞争法",
            "key_articles": [
                "第6条 混淆行为",
                "第8条 虚假宣传",
                "第11条 商业诋毁",
                "第17条 赔偿责任",
                "第20条 行政处罚",
            ],
        },
    ],

    # ---- 电子/制造 (C39) ----
    "C39": [
        {
            "law": "中华人民共和国产品质量法",
            "abbr": "产品质量法",
            "key_articles": [
                "第26条 产品质量要求",
                "第27条 产品标识要求",
                "第32条 生产者责任",
                "第40条 销售者责任",
                "第41条 产品缺陷责任",
            ],
        },
    ],

    # ---- 金融 (J) ----
    "J": [
        {
            "law": "中华人民共和国证券法",
            "abbr": "证券法",
            "key_articles": [
                "第5条 禁止欺诈和误导",
                "第78条 信息披露义务",
                "第85条 虚假陈述责任",
                "第193条 信息披露违规处罚",
            ],
        },
        {
            "law": "中华人民共和国公司法",
            "abbr": "公司法",
            "key_articles": [
                "第20条 禁止滥用股东权利",
                "第147条 董监高忠实勤勉义务",
                "第149条 董监高赔偿责任",
            ],
        },
    ],

    # ---- 房地产 (K) ----
    "K": [
        {
            "law": "中华人民共和国城市房地产管理法",
            "abbr": "房地产管理法",
            "key_articles": [
                "第27条 房地产开发项目验收",
                "第38条 禁止转让情形",
                "第44条 商品房预售条件",
                "第45条 商品房预售合同备案",
            ],
        },
    ],

    # ---- 环保 (C25) ----
    "C25": [
        {
            "law": "中华人民共和国环境保护法",
            "abbr": "环保法",
            "key_articles": [
                "第6条 一切单位和个人的环保义务",
                "第42条 排污单位防治责任",
                "第59条 按日连续处罚",
                "第64条 环境损害侵权责任",
            ],
        },
    ],

    # ---- 数据/隐私 (I) ----
    "I": [
        {
            "law": "中华人民共和国个人信息保护法",
            "abbr": "个保法",
            "key_articles": [
                "第13条 处理个人信息的合法性基础",
                "第17条 告知义务",
                "第44条 知情权和决定权",
                "第47条 删除权",
                "第69条 损害赔偿",
            ],
        },
        {
            "law": "中华人民共和国网络安全法",
            "abbr": "网安法",
            "key_articles": [
                "第21条 安全保护义务",
                "第41条 个人信息收集规则",
                "第42条 信息泄露报告",
                "第64条 违规处罚",
            ],
        },
    ],

    # ---- 教育 (P) ----
    "P": [
        {
            "law": "中华人民共和国教育法",
            "abbr": "教育法",
            "key_articles": [
                "第27条 设立学校基本条件",
                "第74条 违规办学责任",
                "第77条 招生违规责任",
            ],
        },
        {
            "law": "中华人民共和国民办教育促进法",
            "abbr": "民促法",
            "key_articles": [
                "第10条 设立审批",
                "第38条 收费管理",
                "第62条 违规处罚",
            ],
        },
    ],

    # ---- 卫生/社会服务 (Q) ----
    "Q": [
        {
            "law": "医疗机构管理条例",
            "abbr": "医疗机构条例",
            "key_articles": [
                "第24条 执业许可证管理",
                "第27条 禁止伪造变造许可证",
                "第44条 违规执业处罚",
            ],
        },
        {
            "law": "医疗纠纷预防和处理条例",
            "abbr": "医纠条例",
            "key_articles": [
                "第2条 医疗纠纷定义",
                "第10条 医疗机构告知义务",
                "第28条 医疗纠纷处理程序",
            ],
        },
    ],

    # ---- 租赁/商务服务 (L) ----
    "L": [
        {
            "law": "中华人民共和国合同法相关司法解释",
            "abbr": "合同法解释",
            "key_articles": [
                "关于格式条款的司法解释",
                "关于违约金的司法解释",
                "关于缔约过失责任的司法解释",
            ],
        },
    ],

    # ---- 交通运输 (G) ----
    "G": [
        {
            "law": "中华人民共和国道路运输条例",
            "abbr": "道运条例",
            "key_articles": [
                "第10条 客运经营许可",
                "第24条 安全生产制度",
                "第64条 违规经营处罚",
            ],
        },
        {
            "law": "中华人民共和国电子商务法",
            "abbr": "电商法",
            "key_articles": [
                "第10条 市场主体登记",
                "第17条 信息披露义务",
                "第38条 平台连带责任",
            ],
        },
    ],
}

# ============================================================
# 1.2 危机类型-法律匹配
# ============================================================

CRISIS_LAW_MAP: Dict[str, List[str]] = {
    "食品安全": ["食安法", "消保法", "民法典"],
    "标签造假": ["食安法", "消保法", "广告法"],
    "过期食品": ["食安法", "消保法"],
    "虚假宣传": ["广告法", "反不正当竞争法", "消保法"],
    "产品质量": ["产品质量法", "消保法", "民法典"],
    "参数虚标": ["广告法", "产品质量法", "消保法"],
    "财务造假": ["证券法", "公司法"],
    "信披违规": ["证券法", "公司法"],
    "环境污染": ["环保法", "民法典"],
    "数据泄露": ["个保法", "网安法", "民法典"],
    "隐私侵犯": ["个保法", "民法典"],
    "合同纠纷": ["民法典", "合同法相关司法解释"],
    "格式条款": ["民法典", "消保法"],
    "医疗事故": ["民法典", "医疗纠纷预防和处理条例"],
    "药品违规": ["药品管理法", "消保法"],
    "假药劣药": ["药品管理法", "民法典"],
    "医美纠纷": ["民法典", "医疗机构管理条例"],
    "教育乱象": ["教育法", "民促法", "消保法"],
    "违规招生": ["教育法", "民促法"],
    "虚假广告": ["广告法", "消保法"],
    "商业诋毁": ["反不正当竞争法", "民法典"],
    "强迫交易": ["民法典", "消保法"],
    "价格欺诈": ["消保法", "民法典"],
    "工程违规": ["民法典", "房地产管理法"],
    "安全生产": ["安全生产法", "民法典"],
    "责任事故": ["民法典", "安全生产法"],
    "违约金争议": ["民法典", "合同法相关司法解释"],
    "知识产权": ["民法典", "专利法", "商标法"],
    "专利侵权": ["专利法", "民法典"],
    "商标侵权": ["商标法", "反不正当竞争法"],
    "劳动纠纷": ["劳动法", "劳动合同法", "民法典"],
    "职业病": ["职业病防治法", "劳动法", "民法典"],
}

# ============================================================
# 1.3 核心函数
# ============================================================

def get_applicable_laws(industry_code: str, crisis_keywords: List[str]) -> List[Dict]:
    """
    根据行业代码和危机关键词，返回适用法律列表。

    Args:
        industry_code: 行业代码，如 "C14"、"J"、"K"
        crisis_keywords: 危机关键词列表，如 ["食品安全", "标签造假"]

    Returns:
        List[Dict]: 每项包含 law, abbr, key_articles
    """
    results: List[Dict] = []
    seen: set = set()

    # 1. 从危机类型匹配
    for kw in crisis_keywords:
        if kw in CRISIS_LAW_MAP:
            for abbr in CRISIS_LAW_MAP[kw]:
                if abbr not in seen:
                    seen.add(abbr)
                    law_entry = _resolve_by_abbr(abbr)
                    if law_entry:
                        results.append(law_entry)

    # 2. 从行业代码精确匹配
    if industry_code in INDUSTRY_LAW_MAP:
        for entry in INDUSTRY_LAW_MAP[industry_code]:
            if entry["abbr"] not in seen:
                seen.add(entry["abbr"])
                results.append(entry)

    # 3. 大类匹配（如 "C14" → "C" 前缀）
    if len(industry_code) >= 2:
        prefix = industry_code[0]
        all_prefix_entries = _resolve_by_prefix(prefix)
        for entry in all_prefix_entries:
            if entry["abbr"] not in seen:
                seen.add(entry["abbr"])
                results.append(entry)

    # 4. 通用法律
    for entry in INDUSTRY_LAW_MAP.get("universal", []):
        if entry["abbr"] not in seen:
            seen.add(entry["abbr"])
            results.append(entry)

    # 5. 广告/宣传万能匹配 (*)
    for entry in INDUSTRY_LAW_MAP.get("*", []):
        if entry["abbr"] not in seen:
            seen.add(entry["abbr"])
            results.append(entry)

    return results


def _resolve_by_abbr(abbr: str) -> Optional[Dict]:
    """通过缩写查找完整的法律条目。"""
    for entries in INDUSTRY_LAW_MAP.values():
        for entry in entries:
            if entry["abbr"] == abbr:
                return entry
    return None


def _resolve_by_prefix(prefix: str) -> List[Dict]:
    """获取所有以指定前缀开头的行业代码对应的法律。"""
    results = []
    for code, entries in INDUSTRY_LAW_MAP.items():
        if code != "universal" and code != "*" and code.startswith(prefix):
            results.extend(entries)
    return results


def search_articles(law_name: str, crisis_description: str) -> List[str]:
    """
    通过 web 搜索检索具体法条，失败则回退到内置 key_articles。

    搜索格式：'{law_name} {crisis_description} 相关条款'
    优先使用百度搜索，解析返回结果提取条款号。

    Args:
        law_name: 法律全称
        crisis_description: 危机描述文本

    Returns:
        相关条款列表，如 ["第55条 欺诈三倍赔偿", "第20条 真实信息义务"]
    """
    query = f"{law_name} {crisis_description} 相关条款"
    encoded_query = urllib.parse.quote(query)

    # 尝试百度搜索
    try:
        url = f"https://www.baidu.com/s?wd={encoded_query}&rn=10"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            },
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
            # 提取"第X条"格式的条款
            articles = _extract_articles_from_html(html, law_name)
            if articles:
                return articles[:5]
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
        pass

    # 尝试搜狗搜索作为备选
    try:
        url = f"https://www.sogou.com/web?query={encoded_query}"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            },
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
            articles = _extract_articles_from_html(html, law_name)
            if articles:
                return articles[:5]
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
        pass

    # 回退到内置 key_articles
    return _fallback_articles(law_name)


def _extract_articles_from_html(html: str, law_name: str) -> List[str]:
    """
    从 HTML 中提取法条引用。
    匹配模式：第X条 或 第XX条 或 第一百X条
    """
    # 清理 HTML 标签
    clean = re.sub(r"<[^>]+>", " ", html)
    clean = re.sub(r"&nbsp;|&lt;|&gt;|&amp;|&quot;", " ", clean)
    clean = re.sub(r"\s+", " ", clean)

    # 匹配中文条款号
    patterns = [
        r"第[一二三四五六七八九十百千零\d]{1,6}条[^。，；\n]{0,50}",
        r"第\d{1,3}条[^。，；\n]{0,50}",
    ]

    articles = []
    for pat in patterns:
        matches = re.findall(pat, clean)
        for m in matches:
            m = m.strip(" ，。；")
            if m not in articles:
                articles.append(m)

    # 去重并按条款号排序
    return _dedupe_articles(articles)


def _dedupe_articles(articles: List[str]) -> List[str]:
    """法条去重，保留描述更完整的那条。"""
    seen_nums = {}
    result = []
    for art in articles:
        # 提取条款号
        num_match = re.search(r"(第[^条]+条)", art)
        if not num_match:
            result.append(art)
            continue
        num = num_match.group(1)
        if num not in seen_nums or len(art) > len(seen_nums[num]):
            seen_nums[num] = art

    return list(seen_nums.values())


def _fallback_articles(law_name: str) -> List[str]:
    """回退到内置的 key_articles。"""
    for entries in INDUSTRY_LAW_MAP.values():
        for entry in entries:
            if entry["law"] == law_name or entry["abbr"] == law_name:
                return entry.get("key_articles", [])
    return []


def generate_legal_reference(event_context: dict) -> dict:
    """
    一站式：输入事件上下文，返回结构化法律引用。

    Args:
        event_context: {
            "brand": "XX食品",
            "crisis": "标签篡改临期食品",
            "description": "...",
            "industry_code": "C14",
            "crisis_keywords": ["食品安全", "标签造假"],
        }

    Returns:
        {
            "primary_law": "中华人民共和国食品安全法",
            "relevant_articles": [...],
            "penalty_range": "...",
            "precedent_cases": "...",
            "all_laws": [...]  # 所有适用法律的完整列表
        }
    """
    industry_code = event_context.get("industry_code", "")
    crisis_keywords = event_context.get("crisis_keywords", [])
    crisis_description = event_context.get("crisis", "")

    # 自动推断关键词（如果未提供）
    if not crisis_keywords and crisis_description:
        crisis_keywords = _infer_keywords(crisis_description)

    # 获取适用法律
    applicable_laws = get_applicable_laws(industry_code, crisis_keywords)

    if not applicable_laws:
        return {
            "primary_law": "中华人民共和国民法典",
            "relevant_articles": INDUSTRY_LAW_MAP["universal"][0]["key_articles"][:3],
            "penalty_range": "根据《民法典》相关规定，需承担相应的民事赔偿责任",
            "precedent_cases": "类似案例可参考最高人民法院发布的消费者权益保护典型案例",
            "all_laws": [],
        }

    # 选定主法：优先从 crisis_keywords 匹配的第一个法律
    primary = applicable_laws[0]
    primary_law_name = primary["law"]

    # 检索具体条款
    articles = search_articles(primary_law_name, crisis_description)
    if not articles:
        articles = primary.get("key_articles", [])[:3]

    # 惩罚范围
    penalty_range = _build_penalty_text(primary_law_name, crisis_keywords, articles)

    # 同类案例
    precedent_cases = _build_precedent_text(crisis_description, primary_law_name)

    return {
        "primary_law": primary_law_name,
        "relevant_articles": articles,
        "penalty_range": penalty_range,
        "precedent_cases": precedent_cases,
        "all_laws": applicable_laws,
    }


def _infer_keywords(crisis_description: str) -> List[str]:
    """从危机描述文本推断关键词。"""
    keywords = []
    for kw in CRISIS_LAW_MAP:
        if kw in crisis_description:
            keywords.append(kw)
    return keywords


def _build_penalty_text(law_name: str, keywords: List[str], articles: List[str]) -> str:
    """根据法律和关键词构造处罚范围描述文本。"""
    templates = {
        "食品安全法": "根据《食安法》第124条，违法生产经营的食品货值金额不足一万元的，处五万元以上十万元以下罚款；情节严重的，吊销许可证。若涉欺诈行为，消费者可依第148条主张价款十倍或损失三倍的惩罚性赔偿。",
        "药品管理法": "根据《药品管理法》，生产销售假药的，处货值金额十五倍以上三十倍以下罚款；情节严重的，吊销药品批准证明文件直至吊销药品生产许可证。",
        "广告法": "根据《广告法》第55条，发布虚假广告的，处广告费用三倍以上五倍以下罚款，广告费无法计算的，处二十万元以上一百万元以下罚款；情节严重的，可吊销营业执照。",
        "产品质量法": "根据《产品质量法》第49条，生产销售不符合安全标准的产品，责令停止生产销售，没收违法产品，并处货值金额等值以上三倍以下罚款；造成严重后果的，依法追究刑事责任。",
        "证券法": "根据《证券法》第193条，未按规定披露信息或虚假陈述的，责令改正，给予警告，并处五十万元以上五百万元以下罚款；对直接负责的主管人员处二十万元以上二百万元以下罚款。",
        "消保法": "根据《消保法》第55条，经营者有欺诈行为的，应依消费者要求增加赔偿其受到的损失，增加赔偿金额为商品价款或服务费用的三倍；增加赔偿金额不足五百元的，为五百元。",
        "民法典": "根据《民法典》第179条，承担民事责任的方式包括停止侵害、赔偿损失、消除影响、恢复名誉等，可单独或合并适用。",
        "个保法": "根据《个保法》第66条，情节严重的违法行为，处五千万元以下或上一年度营业额百分之五以下罚款，并可能暂停相关业务或吊销许可证。",
    }

    for abbr, text in templates.items():
        if abbr in law_name or law_name in abbr:
            return text

    return "根据相关法律规定，涉事企业面临行政处罚、民事赔偿乃至刑事责任等多重法律风险。"


def _build_precedent_text(crisis_description: str, law_name: str) -> str:
    """构造同类案例简述。"""
    precedents = [
        "类似案例可参考最高人民法院发布的消费者权益保护典型案例（2024年度），其中明确支持了消费者就虚假宣传行为主张惩罚性赔偿的诉求。",
        "同类事件中，市场监管总局已对多家企业作出顶格行政处罚，部分案件已由检察机关提起民事公益诉讼。",
        "参考近期同类案例，执法部门从立案调查到作出行政处罚决定平均周期为60-90天，罚款金额通常在涉案金额的2-5倍之间。",
    ]
    return random.choice(precedents)


# ============================================================
# 辅助：法律全称 → 缩写映射
# ============================================================

LAW_ABBR_MAP = {}
for _entries in INDUSTRY_LAW_MAP.values():
    for _entry in _entries:
        LAW_ABBR_MAP[_entry["law"]] = _entry["abbr"]


def get_law_abbr(law_fullname: str) -> str:
    """获取法律简称。"""
    return LAW_ABBR_MAP.get(law_fullname, law_fullname)
