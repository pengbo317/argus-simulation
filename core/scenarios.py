#!/usr/bin/env python3
"""
Scenario Bank Module (明镜 | Argus)
35 个品牌危机预设场景，支持按行业/分类/人设检索与快速加载。
"""

from typing import Optional
from functools import lru_cache

# ============================================================
# 物理层指标配置（按行业大类）
# 不同行业的物理载体不同：零售看库存、SaaS看DAU、教育看退课率等
# ============================================================

PHYSICAL_METRIC_CONFIG = {
    # 制造业 / 零售 / 餐饮 → 门店库存率
    "manufacturing": {
        "name_cn": "门店库存率",
        "name_en": "Store Inventory",
        "unit": "%",
        "initial": 0.8,
        "disruption_threshold": 0.20,
        "warning_threshold": 0.40,
        "decay_factor": 0.3,
        "label": "库存率"
    },
    # 科技 / 互联网 / 信息 → 日活用户留存率
    "tech": {
        "name_cn": "日活用户留存率",
        "name_en": "DAU Retention",
        "unit": "%",
        "initial": 0.85,
        "disruption_threshold": 0.50,
        "warning_threshold": 0.65,
        "decay_factor": 0.15,
        "label": "用户留存率"
    },
    # 教育 / 培训 → 学员留存率
    "education": {
        "name_cn": "学员留存率",
        "name_en": "Student Retention",
        "unit": "%",
        "initial": 0.85,
        "disruption_threshold": 0.55,
        "warning_threshold": 0.70,
        "decay_factor": 0.20,
        "label": "学员留存率"
    },
    # 金融 / 保险 → 客户资产留存率
    "finance": {
        "name_cn": "客户资产留存率",
        "name_en": "AUM Retention",
        "unit": "%",
        "initial": 0.90,
        "disruption_threshold": 0.60,
        "warning_threshold": 0.75,
        "decay_factor": 0.10,
        "label": "资产留存率"
    },
    # 地产 / 建筑 → 在售项目去化率
    "realestate": {
        "name_cn": "在售项目去化率",
        "name_en": "Project Sales Rate",
        "unit": "%",
        "initial": 0.70,
        "disruption_threshold": 0.30,
        "warning_threshold": 0.50,
        "decay_factor": 0.25,
        "label": "项目去化率"
    },
    # 医疗 / 卫生 → 门诊预约率
    "healthcare": {
        "name_cn": "门诊预约率",
        "name_en": "Clinic Booking Rate",
        "unit": "%",
        "initial": 0.80,
        "disruption_threshold": 0.40,
        "warning_threshold": 0.55,
        "decay_factor": 0.20,
        "label": "门诊预约率"
    },
    # 物流 / 交通 → 准时送达率
    "logistics": {
        "name_cn": "准时送达率",
        "name_en": "On-Time Delivery Rate",
        "unit": "%",
        "initial": 0.88,
        "disruption_threshold": 0.50,
        "warning_threshold": 0.65,
        "decay_factor": 0.18,
        "label": "准时送达率"
    },
    # 媒体 / 内容 → 订阅留存率
    "media": {
        "name_cn": "订阅留存率",
        "name_en": "Subscriber Retention",
        "unit": "%",
        "initial": 0.82,
        "disruption_threshold": 0.45,
        "warning_threshold": 0.60,
        "decay_factor": 0.22,
        "label": "订阅留存率"
    },
    # 默认兜底
    "default": {
        "name_cn": "门店库存率",
        "name_en": "Store Inventory",
        "unit": "%",
        "initial": 0.8,
        "disruption_threshold": 0.20,
        "warning_threshold": 0.40,
        "decay_factor": 0.3,
        "label": "库存率"
    }
}

# 行业代码 → 物理指标大类映射
INDUSTRY_PHYSICAL_MAP = {
    # 农、林、牧、渔业
    "A": "manufacturing",
    # 采矿业 / 制造业 → manufacturing (库存/合格率)
    "B": "manufacturing",
    "C13": "manufacturing", "C14": "manufacturing", "C15": "manufacturing",
    "C16": "manufacturing", "C17": "manufacturing", "C18": "manufacturing",
    "C19": "manufacturing", "C20": "manufacturing", "C21": "manufacturing",
    "C22": "manufacturing", "C23": "manufacturing", "C24": "manufacturing",
    "C25": "manufacturing", "C26": "manufacturing", "C27": "healthcare",
    "C28": "manufacturing", "C29": "manufacturing", "C30": "manufacturing",
    "C31": "manufacturing", "C32": "manufacturing", "C33": "manufacturing",
    "C34": "manufacturing", "C35": "manufacturing", "C36": "manufacturing",
    "C37": "manufacturing", "C38": "manufacturing", "C39": "tech", "C40": "tech",
    "C41": "manufacturing",
    # 电力 / 建筑
    "D": "manufacturing", "E": "realestate",
    # 批发零售 / 物流 / 住宿餐饮
    "F": "manufacturing", "G": "logistics", "H": "manufacturing",
    # 科技 / 信息
    "I": "tech",
    # 金融 / 地产
    "J": "finance", "K": "realestate",
    # 商务 / 科研
    "L": "tech", "M": "tech",
    # 水利环保
    "N": "manufacturing",
    # 居民服务 / 教育 / 卫生
    "O": "manufacturing", "P": "education", "Q": "healthcare",
    # 文体娱乐
    "R": "media",
}


@lru_cache(maxsize=64)
def get_physical_metric(industry_code: str) -> dict:
    """根据行业代码返回物理层指标配置（支持前缀匹配）"""
    group = INDUSTRY_PHYSICAL_MAP.get(industry_code)
    if not group:
        # 前缀匹配：如 J64 不在映射中但 J 在
        for code in sorted(INDUSTRY_PHYSICAL_MAP.keys(), key=lambda x: -len(x)):
            if industry_code.startswith(code):
                group = INDUSTRY_PHYSICAL_MAP[code]
                break
    group = group or "default"
    return PHYSICAL_METRIC_CONFIG.get(group, PHYSICAL_METRIC_CONFIG["default"])


# ============================================================
# 行业代码 → 中文名映射
# ============================================================
INDUSTRY_NAMES_SC = {
    "A": "农、林、牧、渔业",
    "B": "采矿业",
    "C13": "农副食品加工业",
    "C14": "食品制造业",
    "C15": "酒、饮料和精制茶制造业",
    "C16": "烟草制品业",
    "C17": "纺织业",
    "C18": "纺织服装、服饰业",
    "C19": "皮革、毛皮、羽毛及其制品和制鞋业",
    "C20": "木材加工和木、竹、藤、棕、草制品业",
    "C21": "家具制造业",
    "C22": "造纸和纸制品业",
    "C23": "印刷和记录媒介复制业",
    "C24": "文教、工美、体育和娱乐用品制造业",
    "C25": "石油、煤炭及其他燃料加工业",
    "C26": "化学原料和化学制品制造业",
    "C27": "医药制造业",
    "C28": "化学纤维制造业",
    "C29": "橡胶和塑料制品业",
    "C30": "非金属矿物制品业",
    "C31": "黑色金属冶炼和压延加工业",
    "C32": "有色金属冶炼和压延加工业",
    "C33": "金属制品业",
    "C34": "通用设备制造业",
    "C35": "专用设备制造业",
    "C36": "汽车制造业",
    "C37": "铁路、船舶、航空航天和其他运输设备制造业",
    "C38": "电气机械和器材制造业",
    "C39": "计算机、通信和其他电子设备制造业",
    "C40": "仪器仪表制造业",
    "C41": "其他制造业",
    "D": "电力、热力、燃气及水生产和供应业",
    "E": "建筑业",
    "F": "批发和零售业",
    "G": "交通运输、仓储和邮政业",
    "H": "住宿和餐饮业",
    "I": "信息传输、软件和信息技术服务业",
    "J": "金融业",
    "K": "房地产业",
    "L": "租赁和商务服务业",
    "M": "科学研究和技术服务业",
    "N": "水利、环境和公共设施管理业",
    "O": "居民服务、修理和其他服务业",
    "P": "教育",
    "Q": "卫生和社会工作",
    "R": "文化、体育和娱乐业",
}

# ============================================================
# 35 个危机场景库
# ============================================================
SCENARIO_BANK = [
    # === 1 ===
    {
        "id": "scenario_01",
        "brand": "绿源生鲜",
        "crisis": "冷链断裂导致生鲜变质，门店隐瞒售卖",
        "persona_id": "supermarket_leaker",
        "persona_name": "商超爆料员",
        "persona_type": "industry_specific",
        "industry_code": "F",
        "industry_name": "批发和零售业",
        "category": "food_safety",
        "tags": ["冷链", "食品安全", "隐瞒", "生鲜变质", "消费者腹泻"],
        "event_config": {
            "title": "绿源生鲜冷链断裂事件",
            "description": "绿源生鲜多家门店冷链系统因设备老化和维护缺位出现大面积断裂，大量生鲜肉类、乳制品在常温下变质后仍被上架售卖。多名消费者购买后出现呕吐腹泻等症状，门店管理层知情后不仅未下架问题产品，反而要求员工对外统一口径，隐瞒冷链事故，继续销售变质商品牟利。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 2 ===
    {
        "id": "scenario_02",
        "brand": "星辰科技",
        "crisis": "用户隐私数据大规模泄露，官方拖延回应",
        "persona_id": "digital_old_master",
        "persona_name": "数码老法师",
        "persona_type": "industry_specific",
        "industry_code": "I",
        "industry_name": "信息传输、软件和信息技术服务业",
        "category": "data_privacy",
        "tags": ["数据泄露", "隐私安全", "拖延回应", "用户信息", "暗网售卖"],
        "event_config": {
            "title": "星辰科技用户数据泄露事件",
            "description": "星辰科技旗下多款App用户数据库遭黑客入侵，涉及超过800万用户的手机号、身份证号、家庭住址等敏感信息被在暗网公开售卖。事件曝光后星辰科技官方沉默超过72小时，仅通过客服账号发布一句'正在核查'后便再无音讯，引发用户集体恐慌和媒体谴责。",
            "debunk_type": "TEXT_STATEMENT"
        }
    },
    # === 3 ===
    {
        "id": "scenario_03",
        "brand": "云帆教育",
        "crisis": "虚假宣传“保过班”，央视曝光后拒不退款",
        "persona_id": "finance_digger",
        "persona_name": "财经深扒局",
        "persona_type": "industry_specific",
        "industry_code": "O",
        "industry_name": "居民服务、修理和其他服务业",
        "category": "regulatory_violation",
        "tags": ["虚假宣传", "保过班", "央视曝光", "拒不退款", "教育培训"],
        "event_config": {
            "title": "云帆教育虚假宣传事件",
            "description": "云帆教育在全国招生中打出“保过不过全额退”的广告语，收费高达数万元。央视记者暗访发现其所谓“内部渠道”和“命题组老师授课”均为虚假宣传，实际授课教师多为在校大学生兼职。被曝光后云帆教育以各种理由拒绝退款，超千名学员投诉无门，多地监管部门介入调查。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 4 ===
    {
        "id": "scenario_04",
        "brand": "瑞达制药",
        "crisis": "注射剂可见异物，引发全国用药恐慌",
        "persona_id": "medic_whistleblower",
        "persona_name": "医护吐槽社",
        "persona_type": "industry_specific",
        "industry_code": "C27",
        "industry_name": "医药制造业",
        "category": "environmental",
        "tags": ["注射剂", "可见异物", "用药恐慌", "药品安全", "GMP"],
        "event_config": {
            "title": "瑞达制药注射剂异物事件",
            "description": "全国多地医院在瑞达制药生产的氯化钠注射液和葡萄糖注射液中检出可见异物，包括玻璃碎屑和纤维状不明物质。事件经医护人员社交媒体曝光后迅速发酵，多地卫健委紧急要求暂停使用该品牌注射剂，引发全国范围内的用药恐慌，瑞达制药股价连续跌停。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 5 ===
    {
        "id": "scenario_05",
        "brand": "极光物流",
        "crisis": "全国网点罢工，包裹积压丢失无人处理",
        "persona_id": "warehouse_trader",
        "persona_name": "仓储现货商",
        "persona_type": "industry_specific",
        "industry_code": "G",
        "industry_name": "交通运输、仓储和邮政业",
        "category": "service_failure",
        "tags": ["网点罢工", "包裹积压", "快递丢失", "劳资纠纷", "服务中断"],
        "event_config": {
            "title": "极光物流全国网点罢工事件",
            "description": "极光物流因长期拖欠快递员派费和社保缴纳，引发全国超过200个网点快递员集体罢工。大量包裹滞留分拨中心和网点无法派送，生鲜、药品等时效性货物大批腐烂变质。客服电话无人接听，消费者和电商商家损失惨重，社交媒体上投诉帖超过10万条。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 6 ===
    {
        "id": "scenario_06",
        "brand": "恒信商超",
        "crisis": "临期食品涂改生产日期，重新上架售卖",
        "persona_id": "supermarket_leaker",
        "persona_name": "商超爆料员",
        "persona_type": "industry_specific",
        "industry_code": "F",
        "industry_name": "批发和零售业",
        "category": "food_safety",
        "tags": ["临期食品", "涂改日期", "商超", "食品安全", "虚假标签"],
        "event_config": {
            "title": "恒信商超涂改生产日期事件",
            "description": "恒信商超多城市门店被曝系统性涂改临期食品生产日期标签，使用化学溶剂擦除原日期后重新喷码，将过期糕点、熟食、乳制品等重新上架售卖。暗访视频显示员工熟练使用工具进行批量操作，部分食品已超过保质期三个多月仍被当作新鲜商品销售给消费者。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 7 ===
    {
        "id": "scenario_07",
        "brand": "跃动健身",
        "crisis": "多家门店突然闭店，卷款数千万跑路",
        "persona_id": "capital_watcher",
        "persona_name": "资本观察员",
        "persona_type": "universal",
        "industry_code": "O",
        "industry_name": "居民服务、修理和其他服务业",
        "category": "financial_fraud",
        "tags": ["闭店跑路", "卷款", "预付消费", "健身行业", "资金链断裂"],
        "universal_note": "资金链断裂、卷款跑路类危机，直击企业经营基本面，适用所有面向C端收取预付款的行业。",
        "event_config": {
            "title": "跃动健身闭店跑路事件",
            "description": "跃动健身在全国12个城市的38家门店在一夜之间全部关闭，总部人去楼空，法人代表失联。超2万名会员的预付年卡费用和私教课程费总计约5000万元无法退还，部分会员刚办完三年卡不到一周便遭遇闭店。警方已以涉嫌合同诈骗立案侦查，但受害者维权艰难。",
            "debunk_type": "TEXT_STATEMENT"
        }
    },
    # === 8 ===
    {
        "id": "scenario_08",
        "brand": "智联汽车",
        "crisis": "刹车失灵事故频发，官方隐瞒缺陷召回",
        "persona_id": "third_party_tester",
        "persona_name": "第三方测评官",
        "persona_type": "industry_specific",
        "industry_code": "C38",
        "industry_name": "电气机械和器材制造业",
        "category": "service_failure",
        "tags": ["刹车失灵", "交通事故", "隐瞒缺陷", "汽车召回", "安全隐患"],
        "event_config": {
            "title": "智联汽车刹车失灵事件",
            "description": "智联汽车旗下主力车型在全国多地发生刹车失灵导致的交通事故，已有至少6起涉及人员伤亡。多位车主反映4S店以“操作不当”为由推脱责任，内部维修记录却显示刹车系统确实存在设计缺陷。厂家一直未启动召回程序，直至媒体联合第三方机构实测证实制动距离严重超标。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 9 ===
    {
        "id": "scenario_09",
        "brand": "华讯通讯",
        "crisis": "强制员工“996”加班，猝死事件被压热搜",
        "persona_id": "workplace_insider",
        "persona_name": "职场内幕社",
        "persona_type": "universal",
        "industry_code": "I",
        "industry_name": "信息传输、软件和信息技术服务业",
        "category": "service_failure",
        "tags": ["996", "过劳猝死", "压热搜", "劳资矛盾", "加班文化"],
        "universal_note": "劳资纠纷与企业文化类危机，适用于互联网、科技、金融等高压行业，可触发公众对加班文化的广泛共鸣。",
        "event_config": {
            "title": "华讯通讯员工猝死事件",
            "description": "华讯通讯一名28岁程序员在公司连续加班36小时后突发心源性猝死，同事曝光其当月考勤记录显示日均工作超过14小时。事件在社交平台引发巨大关注后，多个相关话题热搜被迅速撤下，疑似公司动用公关预算压制舆论，进一步激化公众对“996”文化的愤怒情绪。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 10 ===
    {
        "id": "scenario_10",
        "brand": "康泰医疗",
        "crisis": "一次性输液器无菌不达标，流入基层医院",
        "persona_id": "drug_watchdog",
        "persona_name": "药监预警君",
        "persona_type": "industry_specific",
        "industry_code": "C27",
        "industry_name": "医药制造业",
        "category": "regulatory_violation",
        "tags": ["输液器", "无菌不达标", "医疗器械", "基层医院", "GMP违规"],
        "event_config": {
            "title": "康泰医疗无菌不达标事件",
            "description": "康泰医疗生产的一次性输液器在省级药监局飞行检查中被检出环氧乙烷残留超标和无菌屏障破损，但该批次产品已通过灰色渠道大量流入基层乡镇卫生院和私人诊所。药监部门初步估算受影响产品超200万套，多地基层医院紧急停用并召回，患者面临院内感染风险。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 11 ===
    {
        "id": "scenario_11",
        "brand": "新潮茶饮",
        "crisis": "门店使用过期奶精、腐烂水果制作饮品",
        "persona_id": "store_avoidance",
        "persona_name": "探店避雷官",
        "persona_type": "industry_specific",
        "industry_code": "C15",
        "industry_name": "酒、饮料和精制茶制造业",
        "category": "food_safety",
        "tags": ["过期食材", "腐烂水果", "饮品安全", "后厨卫生", "连锁品牌"],
        "event_config": {
            "title": "新潮茶饮食品安全事件",
            "description": "新潮茶饮多家加盟店被暗访曝光使用过期超过两个月的奶精粉、腐烂发黑的水果切块制作饮品。员工将发霉的芒果和草莓简单切除腐烂部分后直接使用，后厨老鼠蟑螂随处可见。视频发布后三小时内登上热搜榜第一，全国消费者自发发起抵制行动，品牌方紧急关停涉事门店。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 12 ===
    {
        "id": "scenario_12",
        "brand": "安信保险",
        "crisis": "重疾险理赔玩“文字游戏”，千名投保人集体维权",
        "persona_id": "legal_stickler",
        "persona_name": "法律较真哥",
        "persona_type": "universal",
        "industry_code": "J",
        "industry_name": "金融业",
        "category": "service_failure",
        "tags": ["重疾险", "理赔纠纷", "文字游戏", "集体维权", "保险拒赔"],
        "universal_note": "合同条款纠纷与消费者权益类危机，适用于保险、金融、互联网订阅等依赖格式合同条款的行业。",
        "event_config": {
            "title": "安信保险理赔纠纷事件",
            "description": "安信保险旗下拳头重疾险产品被曝通过严苛的疾病定义和繁琐的理赔流程系统性拒赔。多名罹患恶性肿瘤的投保人在申请赔付时，被以“疾病分期未达条款定义的特定标准”等理由拒赔。千余名投保人联合委托律师发起集体诉讼，媒体深挖发现该产品拒赔率高达行业平均水平的3.2倍。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 13 ===
    {
        "id": "scenario_13",
        "brand": "仁心堂大药房",
        "crisis": "无处方售卖处方药，回收过期药重新包装",
        "persona_id": "old_pharmacist",
        "persona_name": "老药师鉴药",
        "persona_type": "industry_specific",
        "industry_code": "C27",
        "industry_name": "医药制造业",
        "category": "regulatory_violation",
        "tags": ["无处方售药", "处方药", "过期药", "重新包装", "药品流通"],
        "event_config": {
            "title": "仁心堂大药房违规售药事件",
            "description": "仁心堂大药房全国连锁门店被调查发现，店员在未核查处方的情况下大量售卖抗生素、镇静类等处方药，甚至主动建议顾客多买囤货。更严重的是，部分门店从消费者手中低价回收临期和过期药品，重新塑封包装后以正价再次出售，严重威胁患者用药安全。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 14 ===
    {
        "id": "scenario_14",
        "brand": "速达快递",
        "crisis": "暴力分拣导致贵重物品破损，理赔推诿扯皮",
        "persona_id": "industry_leaker",
        "persona_name": "行业爆料姐",
        "persona_type": "universal",
        "industry_code": "G",
        "industry_name": "交通运输、仓储和邮政业",
        "category": "service_failure",
        "tags": ["暴力分拣", "物品破损", "理赔推诿", "快递服务", "消费者维权"],
        "universal_note": "服务流程漏洞与消费投诉类危机，适用于快递物流、电商配送、搬家服务等涉及物品交付的服务行业。",
        "event_config": {
            "title": "速达快递暴力分拣事件",
            "description": "一段速达快递分拨中心内部监控视频流出，画面中分拣员将包裹随意抛扔、脚踢，贵重物品标签的快递同样遭到粗暴对待。多位寄件人反映单反相机、笔记本电脑等物品送达后严重损坏，但理赔时被以“包装不符合规范”、“建议走法律程序”等理由反复推诿，赔付率不足3%。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 15 ===
    {
        "id": "scenario_15",
        "brand": "启航留学",
        "crisis": "伪造海外offer，骗取学生高额中介费",
        "persona_id": "finance_digger",
        "persona_name": "财经深扒局",
        "persona_type": "universal",
        "industry_code": "O",
        "universal_note": "商业欺诈与消费者维权类危机，适用于教育培训、中介服务等预付费高风险行业，直击资金安全和信任底线。",
        "industry_name": "居民服务、修理和其他服务业",
        "category": "regulatory_violation",
        "tags": ["伪造offer", "留学中介", "诈骗", "高额中介费", "教育诚信"],
        "event_config": {
            "title": "启航留学伪造Offer事件",
            "description": "启航留学被多名学生和家长联合举报，称其伪造海外大学录取通知书骗取高额中介服务费。学生缴纳15万至30万元不等的费用后，收到了看似真实的Offer和签证材料，但抵达国外后发现学校并无录取记录，所谓Offer上的校长签名和学校公章均为伪造，数十名学生面临遣返风险。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 16 ===
    {
        "id": "scenario_16",
        "brand": "北方钢铁",
        "crisis": "低品级钢材混装高品级，流入基建工程",
        "persona_id": "futures_report",
        "persona_name": "期货产业研报君",
        "persona_type": "industry_specific",
        "industry_code": "C31",
        "industry_name": "黑色金属冶炼和压延加工业",
        "category": "product_quality",
        "tags": ["钢材", "以次充好", "基建工程", "品级造假", "工程质量"],
        "event_config": {
            "title": "北方钢铁以次充好事件",
            "description": "北方钢铁被内部举报将Q235低品级建筑钢材更换标签后冒充Q345高品级钢材出库，大量流入多个省市的高速公路和桥梁建设项目。第三方检测机构抽样发现钢材屈服强度低于设计要求达30%以上，工程专家评估认为可能影响结构安全寿命，多地紧急叫停使用并启动全面排查。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 17 ===
    {
        "id": "scenario_17",
        "brand": "盛华化工",
        "crisis": "夜间偷排工业废水，周边河流严重污染",
        "persona_id": "env_inspector",
        "persona_name": "环评巡查君",
        "persona_type": "industry_specific",
        "industry_code": "C26",
        "industry_name": "化学原料和化学制品制造业",
        "category": "environmental",
        "tags": ["偷排废水", "河流污染", "化工", "环境违法", "居民健康"],
        "event_config": {
            "title": "盛华化工偷排废水事件",
            "description": "盛华化工被环保志愿者连续蹲点拍摄到夜间通过暗管向周边河流偷排未经处理的工业废水，水体呈深褐色并伴有刺鼻气味。下游多个村庄的饮用水源受到污染，村民反映近期癌症发病率异常升高。环保部门取样检测发现COD、重金属等多项指标严重超标，已责令停产并启动刑事调查。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 18 ===
    {
        "id": "scenario_18",
        "brand": "建业水泥",
        "crisis": "32.5标号冒充42.5标号，导致楼房墙体开裂",
        "persona_id": "site_foreman",
        "persona_name": "工地包工头",
        "persona_type": "industry_specific",
        "industry_code": "C30",
        "industry_name": "非金属矿物制品业",
        "category": "product_quality",
        "tags": ["水泥", "标号造假", "墙体开裂", "建筑安全", "结构隐患"],
        "event_config": {
            "title": "建业水泥标号造假事件",
            "description": "建业水泥被揭露将32.5标号水泥更换包装袋后冒充42.5标号水泥销售，涉及多个在建住宅楼盘。已有多栋交付不到一年的楼房出现大面积墙体开裂、混凝土疏松脱落现象，业主维权时检测发现混凝土抗压强度远低于设计要求。住建部门紧急排查同批次水泥流向的所有在建工程。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 19 ===
    {
        "id": "scenario_19",
        "brand": "盛达地产",
        "crisis": "精装房减配，劣质板材冒充实木装修",
        "persona_id": "renovation_supervisor",
        "persona_name": "装修监理师",
        "persona_type": "industry_specific",
        "industry_code": "K",
        "industry_name": "房地产业",
        "category": "corruption",
        "tags": ["精装房", "减配", "劣质板材", "虚假宣传", "房地产"],
        "event_config": {
            "title": "盛达地产精装房减配事件",
            "description": "盛达地产多个精装楼盘交付后被业主发现装修材料与样板间和合同约定严重不符，合同承诺的实木地板和实木橱柜实际使用的是低密度纤维板贴木皮，部分柜体内部已出现发霉变形。更有业主聘请专业机构检测后发现室内甲醛浓度超标4倍以上，数百户家庭无法正常入住。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 20 ===
    {
        "id": "scenario_20",
        "brand": "锦绣纺织",
        "crisis": "再生化纤冒充100%纯棉，衣物起球缩水严重",
        "persona_id": "fabric_inspector",
        "persona_name": "面料质检官",
        "persona_type": "industry_specific",
        "industry_code": "C17",
        "industry_name": "纺织业",
        "category": "product_quality",
        "tags": ["再生化纤", "纯棉", "面料造假", "起球缩水", "纺织品"],
        "event_config": {
            "title": "锦绣纺织面料造假事件",
            "description": "锦绣纺织旗下多个服装品牌被检测机构曝光，其标签标注为“100%纯棉”的产品实际含棉量不足30%，其余为再生涤纶和粘胶纤维。消费者反映衣物穿着一次后即出现严重起球，洗涤后缩水率高达15%以上。第三方检测确认纤维成分与标签严重不符，涉嫌消费欺诈。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 21 ===
    {
        "id": "scenario_21",
        "brand": "美佳电器",
        "crisis": "空调虚标能效等级，实际耗电量超标3倍",
        "persona_id": "teardown_guru",
        "persona_name": "拆机测评大神",
        "persona_type": "industry_specific",
        "industry_code": "C38",
        "industry_name": "电气机械和器材制造业",
        "category": "product_quality",
        "tags": ["能效虚标", "空调", "耗电量", "拆机测评", "参数造假"],
        "event_config": {
            "title": "美佳电器能效虚标事件",
            "description": "美佳电器多款标注一级能效的空调产品被拆机测评博主实测发现实际耗电量超标近3倍，压缩机型号和换热器面积与能效备案材料严重不符。博主将实测用电数据与国家能效标识管理中心备案参数进行对比后公开，引发全行业能效虚标风波，市场监管总局宣布对美佳电器立案调查。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 22 ===
    {
        "id": "scenario_22",
        "brand": "惠民燃气",
        "crisis": "燃气费莫名暴涨，官方称“计量正常”拒绝核查",
        "persona_id": "livelihood_complainer",
        "persona_name": "民生吐槽君",
        "persona_type": "universal",
        "industry_code": "D",
        "industry_name": "电力、热力、燃气及水生产和供应业",
        "category": "regulatory_violation",
        "tags": ["燃气费", "计量异常", "拒绝核查", "民生问题", "垄断企业"],
        "universal_note": "民生基础设施与服务垄断类危机，适用于水电气暖等公用事业领域，天然具备全民关注度和舆论爆发力。",
        "event_config": {
            "title": "惠民燃气计费异常事件",
            "description": "入冬以来，惠民燃气覆盖区域数十万居民用户反映燃气费账单金额较往年同期暴涨三到五倍，部分家庭月费用从两三百元猛增至上千元。用户多次要求入户核查燃气表，均被以“系统数据显示计量正常”为由拒绝。媒体实测发现多个小区燃气表在未用气状态下自转走字，疑存在大面积计量故障。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 23 ===
    {
        "id": "scenario_23",
        "brand": "乐途旅游",
        "crisis": "低价团强制购物，不消费不让离开景区",
        "persona_id": "store_avoidance",
        "persona_name": "探店避雷官",
        "persona_type": "industry_specific",
        "industry_code": "H",
        "industry_name": "住宿和餐饮业",
        "category": "corruption",
        "tags": ["强制购物", "低价团", "旅游陷阱", "消费者权益", "导游胁迫"],
        "event_config": {
            "title": "乐途旅游强制购物事件",
            "description": "乐途旅游推出的“99元云南五日游”低价团被游客全程录像曝光，导游在行程中要求每位游客必须消费满3000元以上，否则将大巴车停在景区停车场不让离开，并威胁“不买到酒店也不安排住宿”。多名老年游客被迫购买高价玉石和药材，退团时又被索要一笔高额违约金。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 24 ===
    {
        "id": "scenario_24",
        "brand": "绿农农资",
        "crisis": "假化肥导致千亩玉米绝收，农户索赔无门",
        "persona_id": "maintenance_exposer",
        "persona_name": "设备维保爆料师",
        "persona_type": "industry_specific",
        "industry_code": "C26",
        "industry_name": "化学原料和化学制品制造业",
        "category": "regulatory_violation",
        "tags": ["假化肥", "农作物绝收", "农资", "农户维权", "坑农害农"],
        "event_config": {
            "title": "绿农农资假化肥事件",
            "description": "绿农农资经销的多个品牌复合肥被农户送检后发现氮磷钾有效含量几乎为零，实际填充物为染色的泥土和工业废渣。使用该化肥的千余亩玉米地出现大面积黄叶、矮化直至绝收，涉及四个县近百户农民。农户多次上门索赔被拒，经销商和厂家相互推诿，当地农业部门已取样送检。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 25 ===
    {
        "id": "scenario_25",
        "brand": "雅诗美妆",
        "crisis": "口红铅汞含量超标7倍，长期使用致皮肤损伤",
        "persona_id": "ingredient_analyst",
        "persona_name": "成分拆解师",
        "persona_type": "industry_specific",
        "industry_code": "C26",
        "industry_name": "化学原料和化学制品制造业",
        "category": "product_quality",
        "tags": ["重金属超标", "口红", "铅汞", "皮肤损伤", "化妆品安全"],
        "event_config": {
            "title": "雅诗美妆重金属超标事件",
            "description": "雅诗美妆旗下畅销唇膏系列被独立检测机构爆出铅含量超标国家标准7倍、汞含量超标4倍。多名长期使用的消费者在社交平台晒出唇部色素沉着、反复脱皮甚至溃烂的照片，呼吁监管部门介入。品牌方最初声称“符合企业标准”，后在被央视点名后匆忙下架涉事产品但拒绝公开召回。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 26 ===
    {
        "id": "scenario_26",
        "brand": "爱婴宝",
        "crisis": "婴儿纸尿裤菌落总数超标，引发宝宝红臀",
        "persona_id": "mommy_reviewer",
        "persona_name": "母婴测评师",
        "persona_type": "industry_specific",
        "industry_code": "C29",
        "industry_name": "橡胶和塑料制品业",
        "category": "food_safety",
        "tags": ["纸尿裤", "菌落超标", "婴儿红臀", "母婴安全", "卫生用品"],
        "event_config": {
            "title": "爱婴宝纸尿裤卫生事件",
            "description": "爱婴宝婴儿纸尿裤被多名宝妈送检后发现菌落总数超标国家标准12倍，并检出金黄色葡萄球菌。全国多地宝妈群大量反馈宝宝使用后出现严重红臀、皮疹甚至尿路感染，医生明确诊断为接触性皮炎与细菌感染。电商平台评论区涌入数万条差评，部分城市市场监管部门已要求商超下架全部批次。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 27 ===
    {
        "id": "scenario_27",
        "brand": "香满楼餐饮",
        "crisis": "后厨老鼠横行，使用地沟油制作菜品",
        "persona_id": "assembly_line_girl",
        "persona_name": "流水线女工爆料",
        "persona_type": "industry_specific",
        "industry_code": "H",
        "industry_name": "住宿和餐饮业",
        "category": "food_safety",
        "tags": ["后厨卫生", "老鼠", "地沟油", "餐饮安全", "暗访曝光"],
        "event_config": {
            "title": "香满楼餐饮卫生事件",
            "description": "香满楼餐饮旗下知名连锁餐厅后厨被暗访记者拍到触目惊心的画面：老鼠在切菜板上肆意爬行，厨师用客人吃剩的火锅底料回收提炼后重新上桌，炸制食品的油已经发黑粘稠仍在使用。进一步调查发现该餐厅长期从地下渠道采购价格远低于市场价的“精炼油”，疑似地沟油流入餐桌。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 28 ===
    {
        "id": "scenario_28",
        "brand": "清源环保",
        "crisis": "违规填埋工业危废，污染地下水源",
        "persona_id": "env_inspector",
        "persona_name": "环评巡查君",
        "persona_type": "industry_specific",
        "industry_code": "C26",
        "industry_name": "化学原料和化学制品制造业",
        "category": "environmental",
        "tags": ["危废填埋", "地下水污染", "环保违法", "工业废料", "居民健康"],
        "event_config": {
            "title": "清源环保危废填埋事件",
            "description": "清源环保打着“废物资源化利用”的旗号，在郊区租用废弃矿坑违规填埋来自化工厂、电镀厂的高浓度工业危险废物超过五万吨。周边村民饮用水井陆续检出苯系物和重金属超标，部分村民体检发现肝功能异常和血铅超标。生态环境部挂牌督办，初步估算土壤和地下水修复费用超过三亿元。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 29 ===
    {
        "id": "scenario_29",
        "brand": "飞驰新能源",
        "crisis": "电动车电池自燃，官方篡改行车数据",
        "persona_id": "teardown_guru",
        "persona_name": "拆机测评大神",
        "persona_type": "industry_specific",
        "industry_code": "C38",
        "industry_name": "电气机械和器材制造业",
        "category": "product_quality",
        "tags": ["电池自燃", "电动车", "篡改数据", "安全隐患", "新能源"],
        "event_config": {
            "title": "飞驰新能源电池自燃事件",
            "description": "飞驰新能源旗下电动车在三个月内发生至少四起静止状态电池自燃事故，其中一起烧毁地下车库并波及周边十余辆汽车。事故车主发现厂家在未经车主同意的情况下远程篡改了车辆后台数据，将充电频率和电池温度等关键安全记录全部清除，企图毁灭证据逃避责任。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 30 ===
    {
        "id": "scenario_30",
        "brand": "通达物流",
        "crisis": "仓储货物混放，易燃易爆品与食品同仓",
        "persona_id": "warehouse_undercover",
        "persona_name": "仓储暗访人",
        "persona_type": "industry_specific",
        "industry_code": "G",
        "industry_name": "交通运输、仓储和邮政业",
        "category": "corruption",
        "tags": ["仓储混放", "易燃易爆", "食品安全", "安全隐患", "违规仓储"],
        "event_config": {
            "title": "通达物流违规仓储事件",
            "description": "通达物流位于城郊的大型中转仓库被消防和安监部门联合检查发现，大量标注易燃易爆的化工品与食品、日用消费品混合堆放在同一仓库区域内，且消防通道被货物严重堵塞。仓库内部温度监控缺失，夏季仓内温度常超40℃，极易引发化学品泄漏和安全事故，周边三公里内居住着十余万居民。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 31 ===
    {
        "id": "scenario_31",
        "brand": "某老牌乳企",
        "crisis": "历年抽检不合格记录被汇总，引发信任危机",
        "persona_id": "history_archive",
        "persona_name": "历史打假档案",
        "persona_type": "universal",
        "industry_code": "C14",
        "industry_name": "食品制造业",
        "category": "food_safety",
        "tags": ["抽检不合格", "乳制品", "历史记录", "信任危机", "消费者信心"],
        "universal_note": "历史污点与品牌信任类危机，通过时间线串联揭露系统性质量问题，适用于有抽检历史的食品、药品、消费品品牌。",
        "event_config": {
            "title": "某老牌乳企抽检风波事件",
            "description": "有自媒体整理了某知名老牌乳企近五年在全国各地市场监管部门抽检中的所有不合格记录，发现涉及菌落总数超标、蛋白质含量不足、标签违规等多个问题共17次，且每次均以“已整改”草草收场。汇总文章发布后迅速引发消费者对该品牌质量管控能力的系统性质疑，电商平台出现集中退货潮。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 32 ===
    {
        "id": "scenario_32",
        "brand": "某网红雪糕",
        "crisis": "高价低质被吐槽，表情包全网疯传",
        "persona_id": "street_gossiper",
        "persona_name": "市井大喇叭",
        "persona_type": "universal",
        "industry_code": "C14",
        "industry_name": "食品制造业",
        "category": "food_safety",
        "tags": ["高价低质", "网红产品", "表情包", "口碑崩塌", "消费降级"],
        "universal_note": "社交媒体口碑与网络模因类危机，适用于高溢价快消品和网红品牌，情绪传播速度快、品牌调性受损严重。",
        "event_config": {
            "title": "某网红雪糕口碑崩塌事件",
            "description": "某定价高达20元一支的网红雪糕品牌被多位消费者实测后吐槽“口感和三块钱的没区别”，相关吐槽帖和讽刺表情包在社交平台病毒式传播，阅读量超5亿次。网友翻出该品牌创始人曾宣称“成本高所以贵”的言论做成打脸梗图，品牌高端形象一夜崩塌，线下便利店销量暴跌80%。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 33 ===
    {
        "id": "scenario_33",
        "brand": "晨光文具",
        "crisis": "中性笔油墨含苯超标，学生使用后头晕恶心",
        "persona_id": "science_institute",
        "persona_name": "科普研究院",
        "persona_type": "universal",
        "industry_code": "C24",
        "industry_name": "文教、工美、体育和娱乐用品制造业",
        "category": "product_quality",
        "tags": ["苯超标", "油墨", "学生健康", "文具安全", "有害物质"],
        "universal_note": "健康安全隐患与科普传播类危机，适用于面向儿童和学生的消费品，借助科学检测数据和家长焦虑引爆舆论。",
        "event_config": {
            "title": "晨光文具苯超标事件",
            "description": "晨光文具旗下一款畅销中性笔被家长送检发现油墨中苯含量超出国家标准限值5倍以上，多所学校班主任反映班上多名学生使用该款笔后出现不同程度的头晕、恶心和注意力不集中症状。科普博主制作了苯危害的详细科普视频，呼吁全国家长立即停用并保留证据维权，该品牌全系列产品遭到广泛抵制。",
            "debunk_type": "IMAGE_PROOF"
        }
    },
    # === 34 ===
    {
        "id": "scenario_34",
        "brand": "便民超市",
        "crisis": "多款日用品价格虚高，被路人实测对比曝光",
        "persona_id": "street_test_squad",
        "persona_name": "街坊实测小分队",
        "persona_type": "universal",
        "industry_code": "F",
        "industry_name": "批发和零售业",
        "category": "corruption",
        "tags": ["价格虚高", "日用品", "实测对比", "消费欺诈", "超市"],
        "universal_note": "公开价格对比与消费信任类危机，适用于线下零售和社区商业，通过直观的价格差异数据激发消费者对品牌诚信的质疑。",
        "event_config": {
            "title": "便民超市价格虚高事件",
            "description": "便民超市被街坊实测小分队随机抽查发现，洗发水、牙膏、纸巾等日用品的标价普遍高于周边商超30%至60%，同款商品在不同连锁门店间也存在巨大价差且未做明示。实测视频将同一商品在不同超市的价格并列展示后引爆网络，消费者纷纷晒单证实自己长期被高价收割，引发对社区零售定价透明度的全面质疑。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 35 ===
    {
        "id": "scenario_35",
        "brand": "鑫源建材",
        "crisis": "工程围标串标，低价劣质产品中标市政项目",
        "persona_id": "bidding_insider",
        "persona_name": "招投标内鬼",
        "persona_type": "industry_specific",
        "industry_code": "E",
        "industry_name": "建筑业",
        "category": "corruption",
        "tags": ["围标串标", "市政工程", "劣质建材", "公共安全", "招投标腐败"],
        "event_config": {
            "title": "鑫源建材围标串标事件",
            "description": "鑫源建材被内部举报人揭露长期通过围标串标手段垄断当地市政工程材料供应，多家表面独立的竞标企业实为关联公司和白手套。其供应的低价中标的排水管材在多个市政项目中出现开裂渗漏，导致路面反复塌陷和积水，审计部门初步估算仅近三年围标串标涉及金额已超过两亿元。",
            "debunk_type": "MEME_SELF_DEPRECATING"
        }
    },
    # === 36 ===
    {
        "id": "scenario_36",
        "brand": "云烟实业",
        "crisis": "烟叶采购违规使用高毒农药，残留超标流入市场",
        "persona_id": "ingredient_analyst",
        "persona_name": "成分拆解师",
        "persona_type": "industry_specific",
        "industry_code": "C16",
        "industry_name": "烟草制品业",
        "category": "environmental",
        "tags": ["高毒农药", "农残超标", "烟叶", "土壤污染", "种植违规"],
        "event_config": {
            "title": "云烟实业农残超标事件",
            "description": "云烟实业在云南多地的烟叶种植基地被环保组织曝光长期使用国家明令禁止的高毒农药克百威和甲胺磷，土壤和周边水体均检出严重残留。检测报告显示成品烟丝中有机磷农残超出国家限量标准三倍以上，而该公司采购合同中却注明了「绿色种植」标签，涉嫌系统性产地造假。涉及烟田面积超过五万亩，当地农户反映近年来村中癌症发病率异常升高。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 37 ===
    {
        "id": "scenario_37",
        "brand": "风尚服饰",
        "crisis": "会员人脸信息遭泄露，被用于刷脸支付盗刷",
        "persona_id": "fabric_inspector",
        "persona_name": "面料质检官",
        "persona_type": "industry_specific",
        "industry_code": "C18",
        "industry_name": "纺织服装、服饰业",
        "category": "data_privacy",
        "tags": ["人脸信息", "数据泄露", "刷脸支付", "会员隐私", "生物特征"],
        "event_config": {
            "title": "风尚服饰会员数据泄露事件",
            "description": "风尚服饰全国门店的智能试衣镜和会员注册系统被网络安全机构发现存在严重漏洞，黑客可远程获取顾客的高清人脸照片、体型数据和消费记录。超300万会员的人脸信息在暗网打包出售，部分受害者反映其人脸信息被用于支付宝和微信的刷脸支付盗刷。风尚服饰在漏洞被通报后两周才启动修复，期间又有大量新注册会员数据持续外泄。",
            "debunk_type": "PRESS_CONFERENCE"
        }
    },
    # === 38 ===
    {
        "id": "scenario_38",
        "brand": "悦居家具",
        "crisis": "儿童家具甲醛释放量超标8倍，质检报告造假",
        "persona_id": "third_party_tester",
        "persona_name": "第三方测评官",
        "persona_type": "industry_specific",
        "industry_code": "C21",
        "industry_name": "家具制造业",
        "category": "product_quality",
        "tags": ["甲醛超标", "儿童家具", "质检造假", "板材", "室内污染"],
        "event_config": {
            "title": "悦居家具甲醛超标事件",
            "description": "悦居家具旗下「萌趣童年」系列儿童家具被第三方测评机构送检发现，板材甲醛释放量高达国家E1标准的八倍以上，部分产品使用劣质脲醛树脂胶，长期处于甲醛挥发高峰期。更严重的是，该品牌在天猫旗舰店公示的质检报告经与检测机构核实为伪造文件，原始报告显示产品曾在2024年就被判定不合格但从未整改。多地家长反映孩子入住新装修儿童房后反复出现呼吸道感染和皮肤过敏。",
            "debunk_type": "THIRD_PARTY_AUDIT"
        }
    },
    # === 39 ===
    {
        "id": "scenario_39",
        "brand": "永祥纸业",
        "crisis": "造纸废水直排长江支流，沿岸居民饮用水遭污染",
        "persona_id": "warehouse_undercover",
        "persona_name": "仓储暗访人",
        "persona_type": "industry_specific",
        "industry_code": "C22",
        "industry_name": "造纸和纸制品业",
        "category": "environmental",
        "tags": ["废水直排", "长江支流", "饮用水污染", "造纸", "黑液"],
        "event_config": {
            "title": "永祥纸业废水直排事件",
            "description": "永祥纸业位于长江支流沿岸的生产基地被环保暗访团队发现，厂区夜间通过三条暗管将未经任何处理的黑液和漂白废水直接排入河道，排放口水体呈浓黑色并散发强烈恶臭。下游三个乡镇的自来水厂取水口检出可吸附有机卤化物和二噁英类物质超标，数万居民家中自来水出现异味和白色泡沫。生态环境部已挂牌督办，初步评估河流生态修复至少需要八年时间，永祥纸业此前刚获得「绿色工厂」称号。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 40 ===
    {
        "id": "scenario_40",
        "brand": "锦纶化纤",
        "crisis": "核心生产工艺数据被离职高管窃取，流向竞争对手",
        "persona_id": "material_inspector",
        "persona_name": "原料验货老炮",
        "persona_type": "industry_specific",
        "industry_code": "C28",
        "industry_name": "化学纤维制造业",
        "category": "data_privacy",
        "tags": ["商业机密", "高管窃密", "技术泄露", "竞业禁止", "工业间谍"],
        "event_config": {
            "title": "锦纶化纤商业机密泄露事件",
            "description": "锦纶化纤分管技术研发的副总裁在离职前利用管理员权限批量下载了公司过去十年积累的聚合工艺参数、纺丝配方和催化剂配比等核心数据，总容量超过2TB。该高管随后加入国外竞争对手企业担任首席技术官，三个月后竞争对手推出了与锦纶化纤几乎完全一致的高强工业丝产品，并以低于市场30%的价格抢占客户。锦纶化纤报案后，公安部门以涉嫌侵犯商业秘密罪立案侦查，但损失市场份额已难以挽回。",
            "debunk_type": "LEGAL_WARNING"
        }
    },
    # === 41 ===
    {
        "id": "scenario_41",
        "brand": "鑫冶有色",
        "crisis": "虚增精炼铜产量，骗取银行供应链贷款超20亿",
        "persona_id": "futures_report",
        "persona_name": "期货产业研报君",
        "persona_type": "industry_specific",
        "industry_code": "C32",
        "industry_name": "有色金属冶炼和压延加工业",
        "category": "financial_fraud",
        "tags": ["虚增产量", "供应链金融", "骗贷", "仓单造假", "重复质押"],
        "event_config": {
            "title": "鑫冶有色骗贷事件",
            "description": "鑫冶有色被审计机构发现在过去三年间通过虚增产成品入库记录、伪造第三方仓单和重复质押同一批电解铜的方式，从六家银行骗取供应链贷款累计超过20亿元。实际仓库盘点显示，企业申报的十万吨电解铜库存中仅有不足两万吨真实存在，其余均为「空气仓单」。多家银行已启动紧急抽贷程序，鑫冶有色资金链当即断裂，近千名供货商货款被拖欠，期货市场铜价出现剧烈波动。",
            "debunk_type": "THIRD_PARTY_AUDIT"
        }
    },
    # === 42 ===
    {
        "id": "scenario_42",
        "brand": "固安锁具",
        "crisis": "智能门锁指纹模块缺陷，陌生人可任意开锁",
        "persona_id": "site_foreman",
        "persona_name": "工地包工头",
        "persona_type": "industry_specific",
        "industry_code": "C34",
        "industry_name": "通用设备制造业",
        "category": "product_quality",
        "tags": ["智能门锁", "指纹缺陷", "安全隐患", "任意开锁", "家庭安全"],
        "event_config": {
            "title": "固安锁具安全缺陷事件",
            "description": "固安锁具旗舰款智能门锁被信息安全实验室检测发现存在重大指纹识别漏洞：当使用特定材质的导电硅胶膜覆盖任意手指按压识别区时，系统均判定为合法指纹并开锁，成功率高达90%以上。该型号产品已销售超过50万套，覆盖全国大量居民家庭和短租公寓。漏洞被公开后，多地派出所接到入室盗窃报案，业主回看监控发现窃贼仅用一片透明薄膜即轻松开门，全程不到十秒。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 43 ===
    {
        "id": "scenario_43",
        "brand": "锐思电子",
        "crisis": "消费级无人机强制上传飞行数据至境外服务器",
        "persona_id": "teardown_guru",
        "persona_name": "拆机测评大神",
        "persona_type": "industry_specific",
        "industry_code": "C39",
        "industry_name": "计算机、通信和其他电子设备制造业",
        "category": "data_privacy",
        "tags": ["无人机", "数据外传", "境外服务器", "隐私泄露", "地理信息"],
        "event_config": {
            "title": "锐思电子数据外传事件",
            "description": "锐思电子旗下消费级无人机被网络安全研究员拆解固件后发现，所有飞行数据——包括GPS轨迹、拍摄的高清照片和视频缩略图、WiFi网络名称和密码——均被强制加密上传至位于境外某国的三台服务器。用户即便在APP中选择「离线模式」也无法阻止数据传输，内置的eSIM卡会在连接WiFi前自动通过蜂窝网络完成上传。该无人机在国内销量超过百万台，大量涉及军事禁区、政府机关周边的敏感地理信息面临泄露风险。",
            "debunk_type": "LEGAL_WARNING"
        }
    },
    # === 44 ===
    {
        "id": "scenario_44",
        "brand": "精仪科技",
        "crisis": "财报虚增研发投入骗补，实际研发费用不足宣称十分之一",
        "persona_id": "digital_old_master",
        "persona_name": "数码老法师",
        "persona_type": "industry_specific",
        "industry_code": "C40",
        "industry_name": "仪器仪表制造业",
        "category": "financial_fraud",
        "tags": ["研发投入造假", "骗补", "高新技术企业", "财务造假", "税收优惠"],
        "event_config": {
            "title": "精仪科技骗补事件",
            "description": "精仪科技作为国家级高新技术企业和专精特新「小巨人」，被财经深扒机构发现其年报中披露的年均研发投入超过1.2亿元实为严重注水。实际调查显示，公司将大量生产线工人工资和市场推广费用包装后计入研发支出，真正用于技术开发的费用不足宣称的十分之一。通过虚增研发投入，精仪科技在过去五年间骗取高新技术企业所得税减免和政府专项补贴合计约3.5亿元。审计署已将此案移送公安部门，公司股票被实施退市风险警示。",
            "debunk_type": "THIRD_PARTY_AUDIT"
        }
    },
    # === 45 ===
    {
        "id": "scenario_45",
        "brand": "鼎信咨询",
        "crisis": "出具虚假资产评估报告，协助企业骗取银行贷款",
        "persona_id": "finance_digger",
        "persona_name": "财经深扒局",
        "persona_type": "industry_specific",
        "industry_code": "L",
        "industry_name": "租赁和商务服务业",
        "category": "financial_fraud",
        "tags": ["虚假评估", "骗贷", "资产评估", "银行坏账", "中介串通"],
        "event_config": {
            "title": "鼎信咨询虚假评估事件",
            "description": "鼎信咨询被监管部门调查发现，在近三年出具的超过200份资产评估报告中，存在系统性高估抵押物价值的行为。一块市场价不足500万元的工业用地被评估为3800万元，一套已抵押给三家的厂房重复评估用于向不同银行申请贷款。通过出具虚假评估报告，鼎信咨询协助多家企业骗取银行贷款总额超过15亿元，目前已形成不良贷款超过6亿元，涉及三家城商行和两家农商行的资产质量受到严重影响。",
            "debunk_type": "LEGAL_WARNING"
        }
    },
    # === 46 ===
    {
        "id": "scenario_46",
        "brand": "安康体检",
        "crisis": "体检中心与药企利益输送，伪造体检报告推销保健品",
        "persona_id": "medic_whistleblower",
        "persona_name": "医护吐槽社",
        "persona_type": "industry_specific",
        "industry_code": "Q",
        "industry_name": "卫生和社会工作",
        "category": "corruption",
        "tags": ["体检造假", "利益输送", "保健品", "过度医疗", "药企回扣"],
        "event_config": {
            "title": "安康体检利益输送事件",
            "description": "安康体检全国连锁体检中心被内部员工举报，存在系统性的「报告定制」操作：体检系统后台可根据合作药企的需求自动调整体检指标异常项，将大量健康人群判定为「亚健康」或「高风险」，随后由驻点药企销售人员当场推荐价格数千元的保健品和理疗套餐。暗访记者以正常体检者身份在五家门店体验，四份报告均出现不同程度的异常指标，但同一批血液样本在三甲医院复检全部正常。卫健部门已介入调查。",
            "debunk_type": "SHORT_VIDEO"
        }
    },
    # === 47 ===
    {
        "id": "scenario_47",
        "brand": "鹏程金控",
        "crisis": "未经批准发行理财产品，资金池挪用致百亿兑付危机",
        "persona_id": "legal_stickler",
        "persona_name": "法律较真哥",
        "persona_type": "universal",
        "industry_code": "J",
        "industry_name": "金融业",
        "category": "regulatory_violation",
        "tags": ["非法集资", "资金池", "兑付危机", "理财产品", "金融监管"],
        "universal_note": "金融违规与监管套利类危机，适用于理财、私募、信托等金融行业，天然具备高敏感度和广泛受害者群体。",
        "event_config": {
            "title": "鹏程金控兑付危机事件",
            "description": "鹏程金控在未取得金融监管部门批准的情况下，通过旗下多家关联公司发行「定向融资计划」和「保本收益凭证」等理财产品，面向社会公众募集资金超过120亿元。调查发现其资金运作采用典型的资金池模式——用后期投资者的钱支付前期投资者的本息，且大量资金被挪用于关联房地产项目和实际控制人个人消费。2026年初资金链断裂后，超过八万名投资者的近百亿元本金无法兑付，多地经侦已立案侦查，公司实际控制人出逃境外。",
            "debunk_type": "PRESS_CONFERENCE"
        }
    },
    # === 48 ===
    {
        "id": "scenario_48",
        "brand": "慢生活民宿",
        "crisis": "平台房源信息大面积虚假，到店无房且拒不退款",
        "persona_id": "store_avoidance",
        "persona_name": "探店避雷官",
        "persona_type": "industry_specific",
        "industry_code": "H",
        "industry_name": "住宿和餐饮业",
        "category": "service_failure",
        "tags": ["虚假房源", "到店无房", "拒不退款", "平台失责", "民宿"],
        "event_config": {
            "title": "慢生活民宿虚假房源事件",
            "description": "慢生活民宿平台在五一假期期间爆发大规模投诉：超过三千名消费者在平台预订并支付全款后抵达目的地，发现平台上展示的精美房源照片和地址均为虚假信息，实际位置偏远、房屋破旧甚至根本不存在。消费者联系客服要求退款时，平台以「已与房东结算」为由拒绝退款，且将责任全部推给房东后关闭投诉通道。多地消保委收到集中投诉，部分游客被迫露宿街头或在网吧过夜，社交媒体上「慢生活民宿避雷」话题阅读量超过三亿。",
            "debunk_type": "MEME_COUNTER"
        }
    },
    # === 49 ===
    {
        "id": "scenario_49",
        "brand": "数联科技",
        "crisis": "政企项目围标，高管与评审专家存在利益关联",
        "persona_id": "tech_debunker",
        "persona_name": "科技扒皮王",
        "persona_type": "industry_specific",
        "industry_code": "I",
        "industry_name": "信息传输、软件和信息技术服务业",
        "category": "corruption",
        "tags": ["政企围标", "利益关联", "评审操纵", "政府采购", "科技公司"],
        "event_config": {
            "title": "数联科技政企围标事件",
            "description": "数联科技被匿名举报在多个省级政务云和大数据平台项目中通过围标手段垄断中标。调查发现该公司高管与政府采购评审专家库中至少五名成员存在密切的财务往来——包括专家费以「咨询费」名义高于正常标准十余倍支付，以及评审专家直系亲属在数联科技任职。通过操纵技术评分，数联科技在近三年间拿下了七个省份的政务数字化项目，合同总金额超过18亿元，且中标价格普遍高于其他竞标方报价30%以上。",
            "debunk_type": "THIRD_PARTY_AUDIT"
        }
    },
    # === 50 ===
    {
        "id": "scenario_50",
        "brand": "谷丰食品",
        "crisis": "学生营养餐使用过期冻肉，配送过程无冷链",
        "persona_id": "science_institute",
        "persona_name": "科普研究院",
        "persona_type": "universal",
        "industry_code": "C14",
        "industry_name": "食品制造业",
        "category": "food_safety",
        "tags": ["学生营养餐", "过期冻肉", "冷链缺失", "校园食品安全", "群体腹泻"],
        "universal_note": "校园食品安全类危机，涉及未成年人和公共教育体系，一旦爆发天然具有全民关注度和不可逆的信任损害。",
        "event_config": {
            "title": "谷丰食品学生餐安全事件",
            "description": "谷丰食品为全国超过两百所中小学供应营养午餐，被学生家长暗访发现其使用的冷冻鸡肉和猪肉生产日期最早可追溯至两年前，部分包装上的保质期标签有明显涂改痕迹。配送车辆为普通厢式货车，无任何冷藏设备，夏季车内温度实测超过45摄氏度，冻肉在运输过程中完全化冻并出现异味。多所学校集中爆发学生群体性腹泻和呕吐事件，经疾控部门检测，学生排泄物中检出沙门氏菌和金黄色葡萄球菌，与供餐食品样本高度同源。",
            "debunk_type": "SHORT_VIDEO"
        }
    },

]


# ============================================================
# 工具函数
# ============================================================

@lru_cache(maxsize=256)
def get_scenario(scenario_id: str) -> Optional[dict]:
    """根据场景 ID 获取单个场景。"""
    for s in SCENARIO_BANK:
        if s["id"] == scenario_id:
            return s
    return None


@lru_cache(maxsize=1)
def get_all_scenarios() -> list:
    """返回全部 35 个场景。"""
    return SCENARIO_BANK


@lru_cache(maxsize=64)
def get_scenarios_by_industry(industry_code: str) -> list:
    """按行业代码筛选场景。"""
    return [s for s in SCENARIO_BANK if s["industry_code"] == industry_code]


@lru_cache(maxsize=32)
def get_scenarios_by_category(category: str) -> list:
    """按危机大类筛选场景。"""
    return [s for s in SCENARIO_BANK if s["category"] == category]


@lru_cache(maxsize=128)
def get_scenarios_by_persona(persona_id: str) -> list:
    """按人设 ID 筛选场景。"""
    return [s for s in SCENARIO_BANK if s["persona_id"] == persona_id]


@lru_cache(maxsize=128)
def search_scenarios(keyword: str) -> list:
    """在品牌名和危机描述中搜索关键词。"""
    kw = keyword.lower()
    return [
        s for s in SCENARIO_BANK
        if kw in s["brand"].lower() or kw in s["crisis"].lower()
    ]
