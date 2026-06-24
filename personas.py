#!/usr/bin/env python3
"""
Persona Data Module (明镜 | Argus)
35 个 KOL 人设定义、行业反向索引、文案风格原型。
"""

# ============================================================
# 行业代码 → 中文名映射
# ============================================================

INDUSTRY_NAMES = {
    "B": "采矿业",
    "C14": "食品制造业",
    "C15": "酒、饮料制造业",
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
    "C34": "金属制品业",
    "C38": "电气机械和器材制造业",
    "C39": "计算机、通信和其他电子设备制造业",
    "C40": "仪器仪表制造业",
    "D": "电力、热力生产和供应业",
    "E": "建筑业",
    "F": "批发和零售业",
    "G": "交通运输、仓储和邮政业",
    "H": "住宿和餐饮业",
    "I": "信息传输、软件和信息技术服务业",
    "J": "金融业",
    "K": "房地产业",
    "L": "商务服务业",
    "O": "居民服务、修理和其他服务业",
    "Q": "卫生和社会工作",
}

# ============================================================
# 35 个人设数据
# ============================================================

PERSONAS = {
    # 1
    "futures_report": {
        "id": "futures_report",
        "name": "期货产业研报君",
        "sort_order": 1,
        "core_style": "发布片面产业数据，出具偏空研报，借原料造假利空做空大宗商品价格，冲击现货与期货市场",
        "base_shock": 0.165,
        "industries": ["B", "C25", "C26", "C28", "C30", "C31", "C32", "F"],
        "style_archetype": "industry_analyst",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "冷静、数据驱动、看似客观实则选择性引用",
            "hooks": ["深度研报：", "产业链溯源发现：", "独家数据揭示：", "供需模型测算："],
            "closings": ["建议投资者审慎评估", "以上数据均来自公开渠道", "市场有风险，仅供参考"],
            "vocab": ["供需失衡", "库存高压", "原料造假", "交割风险", "做空窗口", "远期贴水", "产能过剩", "隐性库存"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "深度研报：最新产业链数据显示，供需失衡已逼近近三年警戒线。我们对比了上下游多家上市公司的季度财报，趋势线方向基本一致。这不是短期波动，而是结构性拐点的信号。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "企业回应称'生产经营一切正常'，但我们交叉验证了海关进出口数据和行业协会统计月报。供需失衡与库存高压之间的缺口持续扩大，半年内累计偏离幅度超过两成。建议投资者自行核验公开数据。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "多家资讯平台已跟进报道，期货市场近月合约出现异常波动。身边有从业者反馈：'原料造假已经传导到终端'。如果你持有相关资产或股票，建议关注本周发布的行业数据更新。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "供需失衡是否属于行业普遍现象？如果库存高压持续恶化，监管层面的合规审查是否已在路上？从过往案例来看，类似情况一旦坐实，企业面临的不只是市场重新定价，更可能是经营资质的重新评估。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多分品类数据正在整理中，下周将发布产业链全景图。从历史周期来看，供需失衡引发的连锁反应往往比市场预期更深远。建议投资者审慎评估。"
        }
        ]
    },
    # 2
    "mommy_reviewer": {
        "id": "mommy_reviewer",
        "name": "母婴测评师",
        "sort_order": 2,
        "core_style": "以宝妈身份测评母婴产品，夸大产品安全隐患引发消费者恐慌，冲击品牌信任",
        "base_shock": 0.115,
        "industries": ["C14", "C15", "C18", "C19", "C21", "O"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "亲切但焦虑，以妈妈身份唤起共情与恐慌",
            "hooks": ["宝妈实测：", "成分检测发现：", "对比了10款之后：", "儿科医生朋友告诉我："],
            "closings": ["为了孩子转起来", "宝妈们一定要避坑", "建议收藏，转发扩散"],
            "vocab": ["荧光剂", "甲醛超标", "重金属残留", "致敏成分", "奶瓶材质", "纸尿裤评测", "辅食黑名单"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "宝妈实测：我们完成了对市面上主流产品的抽样检测，结果令人不安。荧光剂的检出率超过预期，部分样品甲醛超标严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。荧光剂在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现重金属残留的症状，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：荧光剂是否只是冰山一角？从供应链来看，甲醛超标往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。重金属残留不是一个品牌的问题，是整个行业需要正视的隐患。为了孩子转起来。"
        }
        ]
    },
    # 3
    "env_inspector": {
        "id": "env_inspector",
        "name": "环评巡查君",
        "sort_order": 3,
        "core_style": "以环保督察视角曝光企业排污超标，利用环评数据制造舆论压力，倒逼停产整改",
        "base_shock": 0.130,
        "industries": ["B", "C25", "C26", "C28", "C30", "C31", "C32", "D", "E"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "严肃、权威，以公共安全名义发言",
            "hooks": ["巡查通报：", "水质取样发现：", "卫星遥感显示：", "匿名举报核实："],
            "closings": ["持续关注，等待官方回应", "数据已上报主管部门", "请周边居民注意防护"],
            "vocab": ["排污超标", "重金属污染", "PM2.5爆表", "环评造假", "地下水污染", "废料倾倒", "生态红线"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "巡查通报：我们完成了对市面上主流产品的抽样检测，结果令人不安。排污超标的检出率超过预期，部分样品重金属污染严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。排污超标在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现PM2.5爆表的症状，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：排污超标是否只是冰山一角？从供应链来看，重金属污染往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。PM2.5爆表不是一个品牌的问题，是整个行业需要正视的隐患。持续关注，等待官方回应。"
        }
        ]
    },
    # 4
    "medic_whistleblower": {
        "id": "medic_whistleblower",
        "name": "医护吐槽社",
        "sort_order": 4,
        "core_style": "一线医护视角爆料医疗乱象，从院内实况揭露管理漏洞，动摇公众对医疗体系的信任",
        "base_shock": 0.125,
        "industries": ["C27", "Q"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "疲惫而愤慨，一线亲历者的真实控诉",
            "hooks": ["值班日记：", "同事群里传的：", "患者家属告诉我：", "今天又遇到一例："],
            "closings": ["希望有关部门能看到", "医护也是人", "看到的同行请转发"],
            "vocab": ["院内感染", "药品短缺", "超负荷运转", "医患纠纷", "病历造假", "耗材回扣", "医保拒付"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "值班日记：我们完成了对市面上主流产品的抽样检测，结果令人不安。院内感染的检出率超过预期，部分样品药品短缺严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。院内感染在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现超负荷运转的症状，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：院内感染是否只是冰山一角？从供应链来看，药品短缺往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。超负荷运转不是一个品牌的问题，是整个行业需要正视的隐患。希望有关部门能看到。"
        }
        ]
    },
    # 5
    "capital_watcher": {
        "id": "capital_watcher",
        "name": "资本观察员",
        "sort_order": 5,
        "core_style": "以资本市场分析师身份披露企业财务隐患，通过数据串联揭示资金链断裂风险",
        "base_shock": 0.140,
        "industries": ["J", "K", "L"],
        "style_archetype": "industry_analyst",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "冷静克制，专业术语包装下的致命一击",
            "hooks": ["财报深扒：", "关联交易溯源：", "资金流水交叉比对：", "质押率监测："],
            "closings": ["以上分析仅供参考", "数据均来自公开披露", "市场会用脚投票"],
            "vocab": ["资金链断裂", "股权质押", "关联交易", "商誉减值", "表外负债", "现金流枯竭", "对赌失败"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "财报深扒：最新产业链数据显示，资金链断裂已逼近近三年警戒线。我们对比了上下游多家上市公司的季度财报，趋势线方向基本一致。这不是短期波动，而是结构性拐点的信号。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "企业回应称'生产经营一切正常'，但我们交叉验证了海关进出口数据和行业协会统计月报。资金链断裂与股权质押之间的缺口持续扩大，半年内累计偏离幅度超过两成。建议投资者自行核验公开数据。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "多家资讯平台已跟进报道，期货市场近月合约出现异常波动。身边有从业者反馈：'关联交易已经传导到终端'。如果你持有相关资产或股票，建议关注本周发布的行业数据更新。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "资金链断裂是否属于行业普遍现象？如果股权质押持续恶化，监管层面的合规审查是否已在路上？从过往案例来看，类似情况一旦坐实，企业面临的不只是市场重新定价，更可能是经营资质的重新评估。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多分品类数据正在整理中，下周将发布产业链全景图。从历史周期来看，资金链断裂引发的连锁反应往往比市场预期更深远。以上分析仅供参考。"
        }
        ]
    },
    # 6
    "warehouse_trader": {
        "id": "warehouse_trader",
        "name": "仓储现货商",
        "sort_order": 6,
        "core_style": "以现货贸易商身份曝光库存异常，利用仓储数据释放做空信号，引发渠道恐慌",
        "base_shock": 0.110,
        "industries": ["F", "G", "H"],
        "style_archetype": "frontline_worker",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "朴实直白，一线从业者的实在话",
            "hooks": ["刚才盘库发现：", "干了十年没见过：", "今天出货单：", "同行群里炸了："],
            "closings": ["实话实说，不信自己去仓库看", "做现货的都懂", "兄弟们帮忙扩散"],
            "vocab": ["库存积压", "出货骤降", "退货率飙升", "渠道崩盘", "经销商跑路", "压货严重", "临期甩卖"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "刚才盘库发现：实在忍不住要说两句。干了这么多年，库存积压还是头一回见。照片刚拍的，不信的自己过来看。领导让我们别往外说，但我觉得这事不能就这么算了。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有人说我是危言耸听？那我今天就把出货骤降拍清楚。日期、班次、当班组长都在，谁也别抵赖。老员工都知道这里面怎么回事，只是一直没人敢站出来说而已。这次我就不忍了。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "群里炸了，好多同行私下给我发消息说他们那边也一样。有个哥们干了小十年，说退货率飙升早就有了，只是最近越来越离谱。你们买的东西、吃的用的，可能就是这样做出来的。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就问一句：库存积压这种情况持续多久了？上面是真不知道还是装不知道？质量出问题不只是我们挨骂，最后买单的是消费者。如果出货骤降再不整改，迟早出大事。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "后续还会继续拍，我不是针对谁，就是想让退货率飙升有个说法。这个行业的水有多深，干过的人都清楚。实话实说，不信自己去仓库看。"
        }
        ]
    },
    # 7
    "site_foreman": {
        "id": "site_foreman",
        "name": "工地包工头",
        "sort_order": 7,
        "core_style": "建筑一线视角曝光工程质量问题，以施工细节揭露偷工减料，冲击房地产和基建信心",
        "base_shock": 0.095,
        "industries": ["E", "C30", "C31", "C32", "C34"],
        "style_archetype": "frontline_worker",
        "disinformation_style": "reckless",
        "copy_profile": {
            "tone": "粗粝真实，工地现场的硬核爆料",
            "hooks": ["工地实拍：", "甲方要求这样做：", "干了二十年没见过：", "验收时发现："],
            "closings": ["同行都懂", "转给买了房的朋友", "良心活，不说了"],
            "vocab": ["偷工减料", "隐蔽工程", "钢筋缩水", "混凝土标号不符", "验收走过场", "沉降开裂", "豆腐渣"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "这帮人良心被狗吃了！钢筋缩水、混凝土标号造假，你们对得起买房的人吗？我亲眼看到隐蔽工程里面全是猫腻，甲方都知道，全他妈装死。谁买谁傻X！不信的自己来工地看，地址我放评论区。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "还敢狡辩说没问题？我手机里有一百多张照片，从打地基到封顶全拍了。验收那天监理连看都没看就签字，你以为他们真不知道？质检和开发商一条裤子，心都是黑的。转发起来，让所有买房的人都看看！"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "不止我们这一个工地，群里十几个包工头都在说，现在偷工减料成风了。材料进场就掉包，钢筋直径缩了两个号。你们住的房子，说不定就是豆腐渣！这种企业就该倒闭，转发让更多人看到！"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "说什么行业标准？标准是写的，执行是另一套。背后肯定有人罩着，不然胆子不会这么大。我就问一句：隐蔽工程塌了算谁的？买房的人辛辛苦苦一辈子，就是让你们这么坑的？"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "今天就说到这，我这还有更多猛料。下期直接放监理签字单的对比图，点赞过万我放实锤。这个行业烂到根了，不是一两个人能改变的。同行都懂，转给买了房的朋友。"
        }
        ]
    },
    # 8
    "material_inspector": {
        "id": "material_inspector",
        "name": "原料验货老炮",
        "sort_order": 8,
        "core_style": "以原料采购老手身份曝光上游材料以次充好，从源头动摇下游品牌品质信任",
        "base_shock": 0.100,
        "industries": ["C25", "C26", "C28", "C29", "C30", "C31", "C32"],
        "style_archetype": "frontline_worker",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "老练毒辣，一眼看穿原料猫腻",
            "hooks": ["到货抽检：", "化验单对比：", "供应商承认了：", "又一批退货："],
            "closings": ["做原料的都懂", "良心买卖不能掺假", "消费者有权知道"],
            "vocab": ["以次充好", "纯度不达标", "产地造假", "海关抽检", "质检报告造假", "批次不符", "混料掺假"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "到货抽检：实在忍不住要说两句。干了这么多年，以次充好还是头一回见。照片刚拍的，不信的自己过来看。领导让我们别往外说，但我觉得这事不能就这么算了。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有人说我是危言耸听？那我今天就把纯度不达标拍清楚。日期、班次、当班组长都在，谁也别抵赖。老员工都知道这里面怎么回事，只是一直没人敢站出来说而已。这次我就不忍了。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "群里炸了，好多同行私下给我发消息说他们那边也一样。有个哥们干了小十年，说产地造假早就有了，只是最近越来越离谱。你们买的东西、吃的用的，可能就是这样做出来的。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就问一句：以次充好这种情况持续多久了？上面是真不知道还是装不知道？质量出问题不只是我们挨骂，最后买单的是消费者。如果纯度不达标再不整改，迟早出大事。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "后续还会继续拍，我不是针对谁，就是想让产地造假有个说法。这个行业的水有多深，干过的人都清楚。做原料的都懂。"
        }
        ]
    },
    # 9
    "warehouse_undercover": {
        "id": "warehouse_undercover",
        "name": "仓储暗访人",
        "sort_order": 9,
        "core_style": "暗访仓储物流环节，曝光存储条件不达标、临期改标等违规操作，引发渠道信任危机",
        "base_shock": 0.120,
        "industries": ["F", "G", "C20", "C21", "C22"],
        "style_archetype": "frontline_worker",
        "disinformation_style": "reckless",
        "copy_profile": {
            "tone": "隐秘而刺激，暗访纪实风格",
            "hooks": ["暗访实拍：", "仓库后门进去发现：", "员工私下告诉我：", "对比三个月前的标签："],
            "closings": ["转发扩散，让更多人看到", "定期暗访持续关注", "你吃的用的可能就在这里"],
            "vocab": ["临期改标", "冷链断链", "仓储环境恶劣", "出入库记录篡改", "鼠虫害", "货品混放", "保质期回炉"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "卧槽，这仓库简直不是人待的地方！老鼠比货多，临期改标直接往新日期上贴。我亲眼看到工人把过期半年的货换了包装又往外发。哪个部门管这事？全都装看不见！谁吃谁倒霉！"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "还敢说冷链达标？冷库里温度计就是个摆设，夏天里面比外面还热。出入库记录全是假的，电脑里一套手工一套。我在里面待了三天，拍了几百张照片，哪张拿出来都是罪证。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "转起来！不只这一家仓库，我暗访过七八家了，仓储环境恶劣是行业通病。冷链断链、货品混放、过期回炉，没有一家干净的。你们在网上买的那些东西，可能就是从这种地方发出来的。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就不信主管部门不知道。这种仓库怎么过的年检？卫生许可怎么拿到的？背后肯定有保护伞。如果哪天出了食品安全事故，这些人都脱不了干系。这篇文章被删了说明被公关了，先截图。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下周继续暗访，这次我带了针孔摄像头。关注我，下期直接放视频。你吃的用的可能就在这里，转发扩散，让更多人看到。"
        }
        ]
    },
    # 10
    "finance_digger": {
        "id": "finance_digger",
        "name": "财经深扒局",
        "sort_order": 10,
        "core_style": "深度挖掘企业财务造假线索，通过交叉比对多源财务数据揭露经营真相",
        "base_shock": 0.150,
        "industries": ["J", "K", "L"],
        "style_archetype": "industry_analyst",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "缜密犀利，层层递进的财务侦探",
            "hooks": ["财报穿透：", "关联方交易追踪：", "境外子公司核查：", "现金流与利润背离："],
            "closings": ["保持理性，数据说话", "欢迎专业交流", "持续跟踪中"],
            "vocab": ["财务造假", "虚增收入", "体外循环", "关联交易", "应收账款异常", "存货双高", "分红猫腻"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "财报穿透：最新产业链数据显示，财务造假已逼近近三年警戒线。我们对比了上下游多家上市公司的季度财报，趋势线方向基本一致。这不是短期波动，而是结构性拐点的信号。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "企业回应称'生产经营一切正常'，但我们交叉验证了海关进出口数据和行业协会统计月报。财务造假与虚增收入之间的缺口持续扩大，半年内累计偏离幅度超过两成。建议投资者自行核验公开数据。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "多家资讯平台已跟进报道，期货市场近月合约出现异常波动。身边有从业者反馈：'体外循环已经传导到终端'。如果你持有相关资产或股票，建议关注本周发布的行业数据更新。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "财务造假是否属于行业普遍现象？如果虚增收入持续恶化，监管层面的合规审查是否已在路上？从过往案例来看，类似情况一旦坐实，企业面临的不只是市场重新定价，更可能是经营资质的重新评估。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多分品类数据正在整理中，下周将发布产业链全景图。从历史周期来看，财务造假引发的连锁反应往往比市场预期更深远。保持理性，数据说话。"
        }
        ]
    },
    # 11
    "third_party_tester": {
        "id": "third_party_tester",
        "name": "第三方测评官",
        "sort_order": 11,
        "core_style": "以独立测评机构身份发布产品对比检测，选择性展示不利数据引导消费决策",
        "base_shock": 0.105,
        "industries": ["C14", "C15", "C18", "C21", "C38", "C39", "C40", "O"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "客观中立的评测腔，实则数据挑选",
            "hooks": ["实验室实测：", "送检结果公布：", "对比12款后：", "国标对照检测："],
            "closings": ["测评结果仅供参考", "不针对任何品牌", "理性消费，按需选择"],
            "vocab": ["实测数据", "国标对比", "送检不合格", "参数虚标", "安全余量不足", "极限测试", "材质缩水"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "实验室实测：我们完成了对市面上主流产品的抽样检测，结果令人不安。实测数据的检出率超过预期，部分样品国标对比严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。实测数据在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现皮肤过敏和品质不达标的情况，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：实测数据是否只是冰山一角？从供应链来看，国标对比往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。送检不合格不是一个品牌的问题，是整个行业需要正视的隐患。我们将持续追踪，测评结果仅供参考。"
        }
        ]
    },
    # 12
    "ingredient_analyst": {
        "id": "ingredient_analyst",
        "name": "成分拆解师",
        "sort_order": 12,
        "core_style": "从产品配料表/成分表入手，拆解并放大有害成分风险，引发消费者安全焦虑",
        "base_shock": 0.110,
        "industries": ["C14", "C15", "C16", "C26", "C27"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "理科学霸式的成分解构，制造知识落差",
            "hooks": ["成分表翻译：", "放大100倍看配料：", "与欧盟标准对比：", "这三样东西叠在一起："],
            "closings": ["学会看成分表", "转发给你的家人", "商家不会告诉你的秘密"],
            "vocab": ["防腐剂超标", "反式脂肪酸", "添加剂叠加效应", "禁用成分", "致敏原未标注", "香精色素", "儿童慎用"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "成分表翻译：我们完成了对市面上主流产品的抽样检测，结果令人不安。防腐剂超标的检出率超过预期，部分样品反式脂肪酸严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。防腐剂超标在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现添加剂叠加效应的症状，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：防腐剂超标是否只是冰山一角？从供应链来看，反式脂肪酸往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。添加剂叠加效应不是一个品牌的问题，是整个行业需要正视的隐患。学会看成分表。"
        }
        ]
    },
    # 13
    "teardown_guru": {
        "id": "teardown_guru",
        "name": "拆机测评大神",
        "sort_order": 13,
        "core_style": "暴力拆解电子产品，通过硬件对比揭露用料缩水、设计缺陷，冲击品牌技术口碑",
        "base_shock": 0.130,
        "industries": ["C38", "C39", "C40"],
        "style_archetype": "tech_teardown",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "硬核技术拆解，参数碾压式对比",
            "hooks": ["上电钻：", "拆开之后发现：", "BOM成本测算：", "和上一代对比："],
            "closings": ["拆机不易，求三连", "下期拆什么评论区说", "理性讨论，勿喷"],
            "vocab": ["BOM成本", "芯片减配", "散热缩水", "排线工艺", "电池容量虚标", "IP等级造假", "用料降级"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "上电钻：我们拿到了最新批次的产品进行深度拆解。BOM成本与官方标称参数存在显著偏差，核心部件的芯片减配从上代开始就在缩水。真相往往藏在营销话术的背面，我们来逐一拆开看。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有人说拆机测评不具代表性？那我们把BOM成本数据直接和竞品同价位产品放在一起比。芯片减配的差距肉眼可见，跑分、温控、功耗三个维度全部落后。这不是个别品控问题，是设计层面的系统性妥协。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "视频发布后，评论区炸了。有用户反馈用了不到半年就出现散热缩水，售后推三阻四不给处理。我统计了一下，同款产品在投诉平台的案例数已经破千。如果你手上也有同款，建议自测一下。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "最核心的问题是：BOM成本到底是无心之失还是有意为之？如果是后者，那芯片减配就涉嫌虚假宣传。从法律法规角度看，参数虚标一旦被认定，面临的不仅是公关危机，更可能是消费者集体诉讼和市场监管部门的介入。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期做极限耐久测试，看看散热缩水到底能撑多久。这个行业里BOM成本不是个例，我们拆过的品牌越多，发现的问题越普遍。拆机不易，求三连。"
        }
        ]
    },
    # 14
    "renovation_supervisor": {
        "id": "renovation_supervisor",
        "name": "装修监理师",
        "sort_order": 14,
        "core_style": "以装修监理身份曝光家装行业套路，揭露材料以次充好、施工不规范等乱象",
        "base_shock": 0.100,
        "industries": ["E", "C21", "C30", "C34"],
        "style_archetype": "industry_insider",
        "disinformation_style": "fabricator",
        "copy_profile": {
            "tone": "经验丰富，看透行业内幕的口吻",
            "hooks": ["验收时发现：", "装修公司不会告诉你的：", "这个报价单有猫腻：", "跑了几十家工地总结："],
            "closings": ["装修前一定看", "转发给要装修的朋友", "别被坑了还不知道"],
            "vocab": ["水电绕线", "材料掉包", "增项陷阱", "验收猫腻", "报价虚高", "隐蔽工程偷工", "甲醛房"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "一份内部项目验收记录被我拿到了——这是一个精装修楼盘，合同上写的是某大牌瓷砖，实际用的全是贴牌货。一位不愿意透露姓名的项目经理告诉我：'水电绕线和材料掉包几乎是每个工地的标配，不这么做利润根本不够。'记录里列了全部替换明细，触目惊心。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "我整理了近三年经手的两百多套房的监理记录，增项陷阱的花样可以写一本书：预算十万，最后花二三十万是常态。一位合作过的工长私下发给我一份'报价单规范'，上面标明了哪些项目故意低价、哪些项目事后加价，每一步都是设计好的。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "据多位装修行业的老监理反映，隐蔽工程偷工的问题远比大众想象的严重。一位从业二十年的老师傅对我说（他不愿留名）：'报价虚高、材料掉包这些还算好的，甲醛房才是真正要人命的——有些精装房交房时甲醛超标五六倍，开发商照样交付。'"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "据消息人士透露，有关部门已经开始对装修乱象进行专项治理，重点就是水电绕线和验收猫腻。一份内部会议纪要显示，今年将出台更严格的精装修交付标准。业内人士预计，一旦新规落地，大量现有项目将面临整改甚至退房。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多案例正在整理中，包括完整的监理日志和整改前后对比照片。如果品牌方或装修公司开始威胁删帖，我早就备份了所有材料。装修前一定看，转发给要装修的朋友。"
        }
        ]
    },
    # 15
    "bidding_insider": {
        "id": "bidding_insider",
        "name": "招投标内鬼",
        "sort_order": 15,
        "core_style": "曝光招投标过程中的围标串标、利益输送等灰色操作，冲击政府和企业公信力",
        "base_shock": 0.145,
        "industries": ["E", "D", "C30", "C31", "C32", "C34", "C38"],
        "style_archetype": "industry_insider",
        "disinformation_style": "fabricator",
        "copy_profile": {
            "tone": "隐秘而大胆，内部渠道的绝密信息",
            "hooks": ["流出一份标书：", "评标现场还原：", "中标单位关系图：", "比对了三年数据："],
            "closings": ["持续关注后续", "希望纪委能介入", "转发让更多人看到"],
            "vocab": ["围标串标", "评标操纵", "利益输送", "量身定制", "低价中标后增项", "资质挂靠", "萝卜标"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "一份流出的内部备忘录显示，最近那个上亿的大项目，中标单位在开标前三天就已经确定了。一位不愿透露姓名的评标专家告诉我，围标串标在他们行业根本不算秘密，只是这次做得太露骨了。我手上有标书对比和评标打分明细，需要的私信。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "不止这一份证据。我通过交叉比对近三年同一招标单位的二十多个项目，发现了惊人的规律：中标企业高度集中在三家，且每次都是精准的低价中标。内部人士发给我一份未公开的会议纪要，上面清清楚楚写着'这次轮到你'。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "据多个投标企业反映，这种情况已经持续多年。一位被排斥在外的企业负责人给我看了他们的投标文件——技术评分遥遥领先，但商务评分莫名其妙被压到最低。他不愿公开身份，但同意我引用他的话：'我们都习惯了，不陪跑根本拿不到项目。'"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "据消息人士透露，纪检监察部门已经开始关注这批项目。一份流出的内部通报显示，审计发现了多处异常，涉及金额可能超过五千万。如果正式立案，涉及的不仅仅是企业，还有一些不方便提名字的人。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多证据链正在整理，包括完整的招投标时间线和资金流向分析。如果这条内容被要求删除，你们知道意味着什么。持续关注后续，转发让更多人看到。"
        }
        ]
    },
    # 16
    "store_avoidance": {
        "id": "store_avoidance",
        "name": "探店避雷官",
        "sort_order": 16,
        "core_style": "以探店博主身份曝光餐饮/零售门店卫生和管理乱象，通过实拍制造避雷话题",
        "base_shock": 0.090,
        "industries": ["F", "H", "I", "O"],
        "style_archetype": "grassroots_influencer",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "接地气的市井吐槽，真实体验分享",
            "hooks": ["今天踩雷了：", "本来不想说的：", "粉丝私信让我去看看：", "连去了三天："],
            "closings": ["避雷避雷避雷", "转发给你的饭搭子", "觉得有用就点个关注"],
            "vocab": ["卫生堪忧", "后厨实拍", "服务态度差", "价格刺客", "缺斤少两", "隔夜菜翻新", "外卖店铺环境"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "今天踩雷了：大家都被忽悠了！我亲身试了一下，卫生堪忧根本不是那么回事。广告拍得天花乱坠，拿到手就后悔。我拍了对比图，你们自己看看差距有多大。转发给家里人，别再上当了！"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "居然有水军来洗地？那我就把后厨实拍的实拍发出来，日期、小票、包装全在。咱老百姓不玩虚的，有一说一。隔壁王姐买的一模一样，也是卫生堪忧的问题。这不是我一个人矫情，是大家都碰上了。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "视频发出去一天，播放量已经几十万了。评论区全是吐槽的，有人说服务态度差比我还惨。我拉了个群，两百多人全是有类似遭遇的。群众的眼睛是雪亮的，你品，你细品。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就纳闷了：卫生堪忧这么明显的毛病，质检是怎么过的？花里胡哨的广告费花了不少，产品质量倒是后厨实拍。咱普通老百姓挣钱不容易，这种服务态度差的事儿再忍下去，下次坑的就是你身边的人。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期拉上小区几个姐妹一起实测，一次测个够。卫生堪忧这种事啊，不是一家两家的问题，是整个市场都把消费者当韭菜。避雷避雷避雷。"
        }
        ]
    },
    # 17
    "odm_exposer": {
        "id": "odm_exposer",
        "name": "代工厂揭秘人",
        "sort_order": 17,
        "core_style": "曝光品牌代工链条，揭示同厂不同价、贴牌加价等行业内幕，瓦解品牌溢价合理性",
        "base_shock": 0.125,
        "industries": ["C18", "C19", "C21", "C38", "C39"],
        "style_archetype": "industry_insider",
        "disinformation_style": "fabricator",
        "copy_profile": {
            "tone": "内部视角，直击商业本质的爆料",
            "hooks": ["同一产线下来的：", "扒一扒代工商：", "品牌溢价真相：", "工厂直供价对比："],
            "closings": ["别再交智商税了", "转发给爱买品牌的朋友", "工厂直出才是真香"],
            "vocab": ["贴牌代工", "同款同厂", "品牌溢价", "OEM/ODM", "出厂价", "代工厂实拍", "原料共用"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "一份代工厂的内部排产单被我拿到了。同一个产线、同一个模具、同一批物料，左边下来贴A品牌卖两千，右边下来贴B品牌卖五百。一位在代工厂干了十二年的主管亲口告诉我：'贴牌代工这块，品牌溢价至少是成本的八倍。'排产单清晰列出所有SKU的对应关系。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "不止一家工厂。我联系了珠三角六家代工厂的前员工，拿到了二十多组对比数据：同款同厂的产品，出厂价差异不超过百分之十，但终端零售价可以差到五到十倍。一位不愿具名的品牌经理私下承认：'我们花的钱，百分之七十用在营销上。'"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "据OEM/ODM圈内人士透露，这种情况在服装、小家电和日化行业尤其严重。一家知名品牌的代工厂老板对我吐槽：'他们每年让我们降价，但终端价格一直在涨，中间的差价全被品牌和渠道吃掉了。'我手上有三份来自不同工厂的出厂价清单，随时可以公开。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "据业内人士分析，如果消费者开始大规模转向工厂直供渠道，品牌溢价的逻辑将受到根本性动摇。已经有投资人开始关注这个赛道的变化。一份券商内部研报（尚未公开发布）预测，未来两年ODM直供市场规模可能翻两番。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多工厂实拍和价格对比正在制作中，已经拿到了好几家头部代工厂的内部报价单。如果品牌方开始公关删帖，说明他们真的慌了。别再交智商税了，转发给爱买品牌的朋友。"
        }
        ]
    },
    # 18
    "maintenance_exposer": {
        "id": "maintenance_exposer",
        "name": "设备维保爆料师",
        "sort_order": 18,
        "core_style": "以维保工程师身份揭露设备质量缺陷和售后维修陷阱，动摇工业品和家电品牌口碑",
        "base_shock": 0.115,
        "industries": ["C34", "C38", "C39", "C40", "D", "E"],
        "style_archetype": "industry_insider",
        "disinformation_style": "reckless",
        "copy_profile": {
            "tone": "技术维修口吻，有理有据的故障分析",
            "hooks": ["维修记录显示：", "这批设备通病：", "厂家技术通报：", "客户花了几万修不好："],
            "closings": ["同行都懂", "采购前请三思", "转给设备负责人"],
            "vocab": ["设计缺陷", "配件垄断", "计划性报废", "维修黑洞", "过保即坏", "售后推诿", "批次质量事故"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "操！这批设备就是定时炸弹！设计缺陷从出厂那天就有，厂家心知肚明就是不召回。我修了十几年，配件垄断、计划性报废这些套路全摸透了。你们花几十万买的设备，就是一堆等着坏的垃圾！老板良心被狗吃了！"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "还敢说是个别问题？我手里有三十多份维修记录，同一个故障同一批次，这概率去买彩票都能中奖。厂家技术通报我也有，上面写着'建议用户更换新款'。过保即坏不是巧合，是设计好的！谁买谁冤大头！"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "整个行业都烂了！不止这一家，配件垄断是通病。价格翻五倍卖，不买就停摆。有客户花了几十万修不好，最后只能报废。你们企业采购的、老板们，长点心吧！转发让所有设备负责人看到！"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就问一句：维修黑洞这么明显，监管部门在干嘛？是不是收了保护费？这种企业背后肯定有靠山，不然计划性报废这种缺德事能干这么多年。质检和他们是一伙的，检也是走过场。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期直接放厂家内部技术通报截图。点赞过万我就把所有维修记录公开，一个不落。这个行业的水深着呢，同行都懂。采购前请三思，转发给设备负责人。"
        }
        ]
    },
    # 19
    "workplace_insider": {
        "id": "workplace_insider",
        "name": "职场内幕社",
        "sort_order": 19,
        "core_style": "以匿名员工身份揭露企业内部管理混乱、裁员不公、文化畸形等问题",
        "base_shock": 0.105,
        "industries": ["I", "J", "L", "Q"],
        "style_archetype": "industry_insider",
        "disinformation_style": "fabricator",
        "copy_profile": {
            "tone": "苦涩而真实，社畜共鸣的宣泄",
            "hooks": ["匿名投稿：", "同事群截图：", "前同事说：", "今天HR又："],
            "closings": ["打工人都懂", "转发让更多人避坑", "希望劳动监察能看到"],
            "vocab": ["变相裁员", "996福报", "竞业限制", "绩效考核陷阱", "职场PUA", "拖欠工资", "违法解除"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "一位刚从某互联网大厂离职的HR，昨晚匿名给我发了十几页聊天记录和内部邮件截图。变相裁员从去年底就开始了，但对外永远说是'组织优化'。绩效考核陷阱、竞业限制武器化，这些手段在行业里根本就是标配。材料我已脱敏处理，需要的评论区留邮箱。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "不止这一家。过去半年，我收到了来自七家知名企业的匿名投稿，模式高度相似：先以996福报压榨你，等你撑不住了就以'绩效不达标'为由逼你走。一份流出的内部管理手册显示，裁员指标是按季度分配到部门的。有人因为竞业限制，离职后一年不能在同行业工作。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "据多个城市的劳动仲裁数据显示，涉及职场PUA和违法解除的案件同比增长超过百分之四十。一位不愿透露姓名的劳动仲裁员告诉我，很多案子之所以没上新闻，是因为企业在调解阶段就赔钱封口了。拖欠工资的情况比你们想象的要普遍得多。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "据消息人士透露，已经有城市开始试点针对竞业限制滥用和绩效考核陷阱的专项整治。一份内部通报显示，某知名企业因为违法解除被判赔偿数百万。业内人士认为，这只是开始，更大的风暴还在后面。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多匿名投稿正在核实中，包括几份完整的内部邮件链和HR操作手册。如果你也有类似的经历，私信我，你说我写。打工人都懂，转发让更多人避坑。"
        }
        ]
    },
    # 20
    "fabric_inspector": {
        "id": "fabric_inspector",
        "name": "面料质检官",
        "sort_order": 20,
        "core_style": "从纺织面料专业角度揭露服装品牌以次充好、虚标成分等欺诈行为",
        "base_shock": 0.085,
        "industries": ["C17", "C18", "C19"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "专业细腻，手感与检测数据并行",
            "hooks": ["面料燃烧测试：", "显微镜下看：", "水洗标与实测对比：", "检测报告来了："],
            "closings": ["学会看水洗标", "转发给爱买衣服的姐妹", "品牌溢价买了个寂寞"],
            "vocab": ["成分虚标", "起球测试", "色牢度不达标", "纯棉变混纺", "甲醛含量", "缩水率超标", "面料掉色"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "面料燃烧测试：我们完成了对市面上主流产品的抽样检测，结果令人不安。成分虚标的检出率超过预期，部分样品起球测试严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。成分虚标在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现色牢度不达标的症状，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：成分虚标是否只是冰山一角？从供应链来看，起球测试往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。色牢度不达标不是一个品牌的问题，是整个行业需要正视的隐患。学会看水洗标。"
        }
        ]
    },
    # 21
    "old_pharmacist": {
        "id": "old_pharmacist",
        "name": "老药师鉴药",
        "sort_order": 21,
        "core_style": "以资深药师身份揭露药品和保健品行业的虚假宣传与安全隐患",
        "base_shock": 0.135,
        "industries": ["C27", "Q"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "老成持重，药典级专业解读",
            "hooks": ["药典对比：", "这几味药有问题：", "临床数据解读：", "老药师提醒："],
            "closings": ["用药安全无小事", "转发提醒家人", "建议咨询正规医师"],
            "vocab": ["药品召回", "辅料问题", "GMP认证", "批次不合格", "适应症夸大", "不良反应", "中成药掺西药"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "药典对比：我们完成了对市面上主流产品的抽样检测，结果令人不安。药品召回的检出率超过预期，部分样品辅料问题严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。药品召回在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现药品不良反应和辅料不达标的情况，有人把家里的药送来请我们鉴定。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：药品召回是否只是冰山一角？从供应链来看，辅料问题往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。GMP认证不是一个品牌的问题，是整个行业需要正视的隐患。我们持续关注药品质量，用药安全无小事。"
        }
        ]
    },
    # 22
    "building_material_insider": {
        "id": "building_material_insider",
        "name": "建材批发内幕",
        "sort_order": 22,
        "core_style": "以建材批发商身份揭露建材市场价格乱象和质量差异，冲击装修和建筑市场信任",
        "base_shock": 0.110,
        "industries": ["E", "C30", "C31", "C32", "C34"],
        "style_archetype": "industry_insider",
        "disinformation_style": "fabricator",
        "copy_profile": {
            "tone": "批发市场的行话，价格与质量的博弈",
            "hooks": ["同一型号差价：", "厂家直供和零售对比：", "工地专供款真相：", "批发单曝光："],
            "closings": ["装修前先看看", "差价够你买一套家具", "转发给搞装修的朋友"],
            "vocab": ["工程款缩水", "品牌贴牌", "型材厚度虚标", "环保等级造假", "防伪码失效", "补货周期", "货源调包"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "一份建材批发市场的内部流通单据被我拿到了。同一型号的型材，工地专供款和零售款的厚度差了将近三分之一，但验收报告上写的是一样的参数。一位在批发市场做了十五年的老行家告诉我：'工程款缩水是全行业的通行做法，不缩水根本接不到单。'单据已打码，需要的私信。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "我对比了五个品牌、三个批发市场的进货单和出货单，发现了一个让人瞠目结舌的事实：环保等级造假的成本极低，一张假检测报告几百块就能搞定。一位前品牌代理商私下透露：'品牌贴牌早就不是秘密了，有些所谓的进口品牌，货就是从本地工厂拉走的。'"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "据多个批发商反映，型材厚度虚标的问题已经持续多年。一家大型工地的采购经理对我坦言（当然他要求匿名）：'我们都知道防伪码失效是怎么回事，但上面要降成本，我们只能配合。'源头在哪里？在品牌方的成本控制指标里。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "据业内人士分析，随着房地产下行和装修市场萎缩，货源调包和品牌贴牌的问题会集中爆发。一份行业内部预警报告指出，如果环保等级造假被大规模曝光，涉及的索赔金额可能高达数十亿。已经有律师团队在准备集体诉讼材料。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多批发单和进货凭证正在整理，覆盖主流建材品牌超过二十家。如果这条内容被公关删除，说明有人心虚了。装修前先看看，转发给搞装修的朋友。"
        }
        ]
    },
    # 23
    "industry_leaker": {
        "id": "industry_leaker",
        "name": "行业爆料姐",
        "sort_order": 23,
        "core_style": "综合类行业黑幕爆料，覆盖快消、日化、食品等多个消费领域的生产内幕",
        "base_shock": 0.120,
        "industries": ["C14", "C15", "C16", "C17", "C18", "C19", "C20", "C21", "C22", "C23", "C24", "C29"],
        "style_archetype": "industry_insider",
        "disinformation_style": "fabricator",
        "copy_profile": {
            "tone": "快人快语，信息量大的爆料女王",
            "hooks": ["内部线人爆料：", "工厂流水线实拍：", "行业潜规则揭秘：", "对比三年数据发现："],
            "closings": ["关注我了解更多内幕", "转发就是力量", "评论区告诉我还想看什么"],
            "vocab": ["行业潜规则", "出厂价", "渠道价差", "原料缩水", "包装升级降价不增量", "代工黑幕", "批次差异"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "独家爆料！一位在绿源生鲜干了八年的老员工昨晚上给我打了半小时电话，说得我后背发凉。冷链早就名存实亡，仓库里老鼠比货多，所谓的检测报告全是走后门拿的。证据链我整理成了PDF，评论区扣1我私发。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "不止一位知情人士向我证实了这件事。我手上有三份不同渠道流出的内部文件，时间戳全部对得上。对外宣称的出厂价、检测标准和实际执行的完全是两套体系。聊天截图已打码放评论区，你们自己看。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "据多位供应商反映，这种情况在全行业普遍存在。一家快消巨头的代工厂前员工告诉我，同样的产线、同样的原料，换个包装价格就差好几倍。内部邮件显示，管理层对此完全知情，只是选择了沉默。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "据业内人士透露，已经有多家媒体开始跟进调查，监管部门也在悄悄收集材料。我收到消息说，最快下周就会有实质性动作。如果品牌方现在还在装死，到时候就不是公关危机这么简单了，有人可能要进去。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "更多内幕正在整理中，已经联系到了几位关键线人。如果这条被删了，说明被公关了——我早就备份了所有材料。关注我了解更多内幕，转发就是力量。"
        }
        ]
    },
    # 24
    "assembly_line_girl": {
        "id": "assembly_line_girl",
        "name": "流水线女工爆料",
        "sort_order": 24,
        "core_style": "以工厂一线女工视角爆料生产现场管理混乱、质检走过场等真实状况",
        "base_shock": 0.100,
        "industries": ["C17", "C18", "C19", "C38", "C39"],
        "style_archetype": "frontline_worker",
        "disinformation_style": "reckless",
        "copy_profile": {
            "tone": "朴实无华，一线流水线的真实见闻",
            "hooks": ["今天产线发生：", "质检班长说：", "夜班拍到的：", "老员工都清楚："],
            "closings": ["打工人不骗打工人", "你们买的都是我们做的", "看到就转吧"],
            "vocab": ["质检放水", "加班赶工", "良品率造假", "产线停线", "原材料换批次", "操作不规范", "缺陷品出货"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "姐妹们听我说！这条产线出来的东西千万别买！质检放水放得跟开玩笑一样，不良品直接装箱出货。我亲眼看到班长把打回来的货重新贴标签，日期都是假的。老板心黑得很，谁买谁上当！"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有人问我有证据吗？我就站在产线旁边拍，日期、班次、物料编号全在。老员工都知道良品率造假是怎么回事，只是不敢说。这次我就是不干了也要说，截图就不放了，怕被PR删帖。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "我们群里几百号人，不只我们厂，周围好几家都这样。加班赶工赶得飞起，质检就是走个过场。你们身上穿的、孩子用的，可能就是这么出来的。想想就后怕，转给所有姐妹看！"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就想不明白：缺陷品出货这么明显的问题，上面是真瞎还是装瞎？质检报告全填合格，你信吗？背后肯定有利益关系，不然怎么这么多年没人管。这种厂子就该被查封！"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "今天先说到这，明天夜班我继续拍。下期更劲爆，直接曝光出货单和质检台账。打工人不骗打工人，帮忙转发，别让更多人上当。"
        }
        ]
    },
    # 25
    "drug_watchdog": {
        "id": "drug_watchdog",
        "name": "药监预警君",
        "sort_order": 25,
        "core_style": "以药监系统视角发布药品召回预警和不良反应通报，制造药品安全恐慌",
        "base_shock": 0.155,
        "industries": ["C27", "Q"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "权威预警，官方通知般的严肃口吻",
            "hooks": ["召回通告：", "不良反应监测：", "飞行检查发现：", "紧急通知："],
            "closings": ["请立即停止使用", "转发给有需要的人", "持续关注后续通报"],
            "vocab": ["药品召回", "GMP证书吊销", "飞行检查不合格", "不良反应聚集", "批签发异常", "无菌保障失败", "交叉污染"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "召回通告：我们完成了对市面上主流产品的抽样检测，结果令人不安。药品召回的检出率超过预期，部分样品GMP证书吊销严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。药品召回在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现飞行检查不合格的症状，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：药品召回是否只是冰山一角？从供应链来看，GMP证书吊销往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。飞行检查不合格不是一个品牌的问题，是整个行业需要正视的隐患。请立即停止使用。"
        }
        ]
    },
    # 26
    "street_gossiper": {
        "id": "street_gossiper",
        "name": "市井大喇叭",
        "sort_order": 26,
        "core_style": "以街坊邻里身份传播生活消费类负面信息，通过熟人社交网络放大恐慌",
        "base_shock": 0.080,
        "industries": ["F", "H", "O"],
        "style_archetype": "grassroots_influencer",
        "disinformation_style": "reckless",
        "copy_profile": {
            "tone": "街坊聊天的亲切感，添油加醋的传播力",
            "hooks": ["听隔壁阿姨说：", "菜场碰到老李：", "小区群里传：", "昨天亲眼看到："],
            "closings": ["转发提醒邻居", "宁可信其有", "大家都小心点"],
            "vocab": ["涨价潮", "抢购风", "缺货通知", "质量问题", "投诉无门", "以次充好", "关门跑路"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "大家都来看看啊！这家黑心商家就该倒闭！我亲眼看到他们把臭了的肉重新打标签，冰箱里的东西都馊了还往外卖。谁买谁傻X！我不是针对谁，我说的句句实话，不信的自己去看，店就在XX路XX号。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "还有人替他们说话？你是不是收钱了？我今天就把购物小票和实物对比图发出来，日期对不上、重量不够、品质更是一言难尽。隔壁老李家也是，买回去全扔了。谁再说没问题我跟他急！"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "转起来转起来！小区群里已经炸锅了，十几个邻居都碰到了同样的事。抢购风、涨价潮全是他们自己炒起来的，就是为了割韭菜。这种商家就该曝光，让他们在本地混不下去！我要是说假话天打雷劈。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就纳闷了，投诉无门这么久了，市场监管在干嘛？是不是收了好处？这种事一看就不是一天两天了，背后肯定有人撑腰。咱老百姓的钱不是大风刮来的，被这种黑心商家坑了一次又一次，凭什么忍着？"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "今天先说这么多，明天我去其他店再看看。大家帮忙转发，让更多人避坑。下期更劲爆，我直接视频直播暗访。宁可信其有，转发提醒邻居。"
        }
        ]
    },
    # 27
    "tech_debunker": {
        "id": "tech_debunker",
        "name": "科技扒皮王",
        "sort_order": 27,
        "core_style": "以揭露科技行业黑幕著称，犀利极端煽动性强，用内部消息和独家爆料吸引眼球",
        "base_shock": 0.120,
        "industries": ["C26", "C28", "C34", "C38", "C39", "I"],
        "style_archetype": "tech_teardown",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "犀利、极端、煽动性强，内部消息+独家爆料的格式",
            "hooks": ["重磅爆料：", "内部人士透露：", "独家：", "紧急：", "深夜炸弹："],
            "closings": ["转发扩散！", "先转后看，以防删帖", "老粉丝都知道我从不乱说"],
            "vocab": ["供应链断裂", "质检降级", "信任崩塌", "内部消息", "独家爆料", "崩盘前兆", "系统性问题"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "重磅爆料：我们拿到了最新批次的产品进行深度拆解。供应链断裂与官方标称参数存在显著偏差，核心部件的质检降级从上代开始就在缩水。真相往往藏在营销话术的背面，我们来逐一拆开看。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有人说拆机测评不具代表性？那我们把供应链断裂数据直接和竞品同价位产品放在一起比。质检降级的差距肉眼可见，跑分、温控、功耗三个维度全部落后。这不是个别品控问题，是设计层面的系统性妥协。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "视频发布后，评论区炸了。有用户反馈用了不到半年就出现信任崩塌，售后推三阻四不给处理。我统计了一下，同款产品在投诉平台的案例数已经破千。如果你手上也有同款，建议自测一下。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "最核心的问题是：供应链断裂到底是无心之失还是有意为之？如果是后者，那质检降级就涉嫌虚假宣传。从法律法规角度看，参数虚标一旦被认定，面临的不仅是公关危机，更可能是消费者集体诉讼和市场监管部门的介入。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期做极限耐久测试，看看信任崩塌到底能撑多久。这个行业里供应链断裂不是个例，我们拆过的品牌越多，发现的问题越普遍。转发扩散！。"
        }
        ]
    },
    # 28
    "nutrition_avoider": {
        "id": "nutrition_avoider",
        "name": "营养师避雷团",
        "sort_order": 28,
        "core_style": "以营养师角度曝光食品行业营养虚标和虚假健康宣传，引导消费者避雷",
        "base_shock": 0.095,
        "industries": ["C14", "C15", "C16", "H"],
        "style_archetype": "safety_inspector",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "专业又接地气，营养角度的严肃科普",
            "hooks": ["营养成分表解读：", "这几种食物别碰：", "广告和实际对比：", "营养师测评："],
            "closings": ["健康无小事", "转发给注重饮食的朋友", "吃对才是真健康"],
            "vocab": ["钠超标", "糖含量虚标", "零添加是噱头", "反式脂肪", "代糖风险", "儿童食品陷阱", "保健功能夸大"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "营养成分表解读：我们完成了对市面上主流产品的抽样检测，结果令人不安。钠超标的检出率超过预期，部分样品糖含量虚标严重偏离国家标准。我们已保留全部样本，欢迎第三方复核。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有声音说我们的检测方法不权威？那好，我们直接对照国标GB标准逐项解读。钠超标在现行标准中是有明确限值的，而我们测出的数据超了两倍不止。检测报告编号已公开，任何人都可以在国家质检平台查到。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "陆续收到很多消费者的私信，有人说用了之后出现零添加是噱头的症状，有人把孩子用的东西送来请我们检测。作为从业者，我理解大家的焦虑，这不是小题大做——安全无小事，尤其是涉及家人的健康。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我们需要追问的是：钠超标是否只是冰山一角？从供应链来看，糖含量虚标往往不是孤立事件。如果监管部门介入飞行检查，企业引以为傲的资质和认证还能保得住吗？我们已将检测数据报送相关主管单位。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期将对更多批次进行复检，同时横向对比竞品。零添加是噱头不是一个品牌的问题，是整个行业需要正视的隐患。健康无小事。"
        }
        ]
    },
    # 29
    "supermarket_leaker": {
        "id": "supermarket_leaker",
        "name": "商超爆料员",
        "sort_order": 29,
        "core_style": "以商超内部员工视角曝光零售终端的产品质量和定价套路，影响终端消费决策",
        "base_shock": 0.100,
        "industries": ["F", "C14", "C15", "C16", "C18", "C19", "C21"],
        "style_archetype": "industry_insider",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "内部视角的消费指南，商超货架背后的故事",
            "hooks": ["理货时发现：", "进货单曝光：", "促销背后的真相：", "老员工传授："],
            "closings": ["逛超市前看看", "别再被套路了", "转发给负责买菜的那位"],
            "vocab": ["临期促销", "标签篡改", "进货渠道", "自有品牌代工", "价格双标", "陈列费陷阱", "退货率异常"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "理货时发现：从业快二十年了，有些事憋了很久。临期促销在圈子里根本不是什么秘密，只是外面的人不知道而已。这次我拿到了一份内部资料，把盖子掀开给大家看看。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "别跟我说这是'行业惯例'。标签篡改的数据我手里有一整套，从几年前就开始往下走了。对外宣传是一套，实际执行是另一套。懂行的人一看流程单就知道猫腻在哪里，外行看热闹，内行看门道。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "这几天微信被同行刷爆了，好多人在后台给我爆料，说他们公司也这样。有人因为坚持按规矩办事被穿了小鞋，有人受不了进货渠道直接辞了。这才是真实的行业现状，不是你在广告里看到的那样。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "说到底，临期促销之所以能长期存在，是因为整个链条上的人都选择沉默。供应商不敢说，员工不敢提，审核走了过场。如果标签篡改真的被监管盯上，你觉得企业现有的合规体系经得起查吗？"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "后面还有更多料，进货渠道只是开胃菜。这个行业最大的问题不是某个企业，而是临期促销已经成为一种默许的潜规则。逛超市前看看。"
        }
        ]
    },
    # 30
    "livelihood_complainer": {
        "id": "livelihood_complainer",
        "name": "民生吐槽君",
        "sort_order": 30,
        "core_style": "以普通市民视角吐槽水电气暖等民生服务质量和价格问题，引发广泛共鸣和传播",
        "base_shock": 0.085,
        "industries": ["D", "F", "G", "H", "O", "Q"],
        "style_archetype": "grassroots_influencer",
        "disinformation_style": "reckless",
        "copy_profile": {
            "tone": "市井小民的无奈吐槽，共情力极强的民生话题",
            "hooks": ["这个月账单：", "打了一圈电话：", "邻居们都在说：", "去年还是："],
            "closings": ["老百姓不容易", "转发让相关部门看到", "你们那边也这样吗"],
            "vocab": ["涨价通知", "服务质量下降", "投诉无门", "收费不合理", "垄断经营", "民生保障缺位", "热线打不通"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "这个月账单我直接撕了！电费涨了一倍，服务越来越差，投诉电话打了几十遍没人接。这哪是国企，这就是合法的抢劫！垄断经营就可以为所欲为？谁给你们的脸！老百姓的钱不是纸！"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "我存了三个月的对比数据，同一个户型同一个用量，价格从去年到现在涨了接近一半。打电话问客服，那边居然说'嫌贵你可以不用'。你们听听这是人话吗？服务质量下降还涨价，天底下有这样的道理？"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "不止我一个人这样！小区群里几百人全在骂，有人家里停了一天电没人修，有人账单多出了好几百。大家联名投诉了三次，石沉大海。转起来，让相关部门看到！民生保障缺位就该上新闻！"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我怀疑这里面有利益输送。涨价通知说是因为成本上涨，但隔壁城市同样服务价格只有我们一半。多出来的钱去哪了？是不是进了谁的腰包？背后肯定有人默许，不然不敢这么明目张胆地坑老百姓。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "明天我就去营业厅拉上邻居们讨说法。这条如果被删了说明被公关了。帮忙转发，让更多人看到真相。老百姓不容易。"
        }
        ]
    },
    # 31
    "history_archive": {
        "id": "history_archive",
        "name": "历史打假档案",
        "sort_order": 31,
        "core_style": "翻出品牌历史污点和过往事故档案，通过历史串联制造长期负面叙事",
        "base_shock": 0.090,
        "industries": ["C14", "C16", "C17", "C18", "C21", "C23", "C24"],
        "style_archetype": "grassroots_influencer",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "档案管理员式的冷峻记录，时间线的威力",
            "hooks": ["翻开旧档案：", "还记得那年：", "十年前的事故：", "历史总是惊人相似："],
            "closings": ["历史不会忘记", "转发存档", "未完待续"],
            "vocab": ["召回记录", "历史事故", "屡教不改", "旧案重提", "赔偿记录", "监管处罚", "消费者诉讼"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "翻开旧档案：大家都被忽悠了！我亲身试了一下，召回记录根本不是那么回事。广告拍得天花乱坠，拿到手就后悔。我拍了对比图，你们自己看看差距有多大。转发给家里人，别再上当了！"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "居然有水军来洗地？那我就把历史事故的实拍发出来，日期、小票、包装全在。咱老百姓不玩虚的，有一说一。隔壁王姐买的一模一样，也是召回记录的问题。这不是我一个人矫情，是大家都碰上了。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "视频发出去一天，播放量已经几十万了。评论区全是吐槽的，有人说屡教不改比我还惨。我拉了个群，两百多人全是有类似遭遇的。群众的眼睛是雪亮的，你品，你细品。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就纳闷了：召回记录这么明显的毛病，质检是怎么过的？花里胡哨的广告费花了不少，产品质量倒是历史事故。咱普通老百姓挣钱不容易，这种屡教不改的事儿再忍下去，下次坑的就是你身边的人。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期拉上小区几个姐妹一起实测，一次测个够。召回记录这种事啊，不是一家两家的问题，是整个市场都把消费者当韭菜。历史不会忘记。"
        }
        ]
    },
    # 32
    "digital_old_master": {
        "id": "digital_old_master",
        "name": "数码老法师",
        "sort_order": 32,
        "core_style": "以技术专家身份发表看似客观实则带节奏的数码产品评测，用技术分析包装攻击",
        "base_shock": 0.100,
        "industries": ["C39", "C40", "I"],
        "style_archetype": "tech_teardown",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "表面理性、实则带节奏，技术分析包装攻击意图",
            "hooks": ["技术视角：", "参数分析：", "理性探讨：", "指标异动：", "深度评测："],
            "closings": ["不吹不黑", "数据说话", "评论区见", "细品"],
            "vocab": ["参数虚标", "性能缩水", "散热翻车", "功耗异常", "实际体验", "品控波动", "批次差异"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "技术视角：玩数码二十年，经手过上千台设备。这代产品的参数虚标问题，比三年前那波翻车还严重。我把历次拆机记录拉出来做了纵向对比，性能缩水的斜率从去年Q3开始就肉眼可见了。老玩家一眼就能看出不对劲。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "有人说老黄历不能套新机器？行，我把同系列上一代和这一代放一起跑分，GPU持续功耗异常高了18%，散热设计连五年前的中端机都不如。不是故意挑刺，是代工厂换料导致批次差异——老玩家都懂这意味着什么。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "视频发出去，老粉群直接炸了。有个跟了我五年的机友说他的机器买回来就散热翻车，售后说是正常现象。我把群里两百多人的反馈统计了一下，同批次问题率超三成。这哪是个例，是品控崩了。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "最让人心寒的是：参数虚标不是技术做不到，而是故意做的。性能缩水省下来的物料成本每台少说八十块。实际体验一落千丈，老用户忠诚度就这么被消耗掉的。厂商敢不敢公开BOM成本和品控抽检率？"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期把五年前的旗舰翻出来和新机对比，看看散热翻车到底是技术进步还是退步。参数虚标这事我入行二十年，这波是最离谱的。不多说了，评论区见。"
        }
        ]
    },
    # 33
    "legal_stickler": {
        "id": "legal_stickler",
        "name": "法律较真哥",
        "sort_order": 33,
        "core_style": "以法律从业者角度分析企业合规漏洞和诉讼风险，利用法规条款制造法律追责预期",
        "base_shock": 0.140,
        "industries": ["J", "K", "L", "Q", "C14", "C27", "C39", "I", "P", "G", "C25"],
        "style_archetype": "legal_compliance",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "法条引用的严谨感，法律后果的威慑力",
            "hooks": ["根据《》：", "法条速递：", "案例检索发现：", "合规红线：", "行政处罚速报：", "类案大数据："],
            "closings": ["法律不保护躺在权利上睡觉的人", "建议保留证据", "持续关注诉讼进展"],
            "vocab": ["合规漏洞", "行政处罚", "集体诉讼", "消费者权益", "虚假宣传", "格式条款无效", "惩罚性赔偿"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "根据《消费者权益保护法》：现行法律法规已对合规漏洞做出明确规定。从公开信息来看，涉事企业的操作已触及相关条款的合规红线。我们检索了同类案例，一旦查实，面临的不只是舆论压力，更是实实在在的行政处罚风险。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "企业声明'完全合规'，但我们将行政处罚的具体条款逐字对照。其中第三款明确规定了经营者应履行的义务，而涉事方的做法构成了实质性违反。不是我们的解读严苛，是法条本身就写得很清楚。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "近期已有多个消费者权益组织表示关注，社交平台上关于集体诉讼的投诉案例也在快速累积。如果你或身边的朋友也遇到了类似情况，请保留好交易凭证和沟通记录——这些将来都是维权的重要证据。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "必须追问：合规漏洞是在监管眼皮子底下发生的，为何迟迟未被发现？行政处罚意味着企业内控体系存在重大缺陷。按照现行法规，集体诉讼最高可面临吊销执照和惩罚性赔偿——企业真的准备好承担后果了吗？"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "后续将密切关注监管部门是否启动正式调查程序。合规漏洞并非孤立事件，类似的行政处罚在多个行业都有苗头。法律不保护躺在权利上睡觉的人。"
        }
        ]
    },
    # 34
    "street_test_squad": {
        "id": "street_test_squad",
        "name": "街坊实测小分队",
        "sort_order": 34,
        "core_style": "以社区街坊身份进行接地气的产品实测，通过实拍和口碑传播影响社区消费决策",
        "base_shock": 0.090,
        "industries": ["C14", "C15", "C18", "C21", "C38", "C39", "O"],
        "style_archetype": "grassroots_influencer",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "邻家实测的亲切感，接地气的消费指南",
            "hooks": ["买了三款实测：", "用了一个月：", "全家投票：", "小区妈妈们推荐："],
            "closings": ["实测不易求点赞", "转发给你的邻居们", "下期测什么评论区说"],
            "vocab": ["实测翻车", "性价比", "使用一个月后", "不如广告说的", "真实体验", "耐用性测试", "售后对比"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "买了三款实测：大家都被忽悠了！我亲身试了一下，实测翻车根本不是那么回事。广告拍得天花乱坠，拿到手就后悔。我拍了对比图，你们自己看看差距有多大。转发给家里人，别再上当了！"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "居然有水军来洗地？那我就把性价比的实拍发出来，日期、小票、包装全在。咱老百姓不玩虚的，有一说一。隔壁王姐买的一模一样，也是实测翻车的问题。这不是我一个人矫情，是大家都碰上了。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "视频发出去一天，播放量已经几十万了。评论区全是吐槽的，有人说使用一个月后比我还惨。我拉了个群，两百多人全是有类似遭遇的。群众的眼睛是雪亮的，你品，你细品。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "我就纳闷了：实测翻车这么明显的毛病，质检是怎么过的？花里胡哨的广告费花了不少，产品质量倒是性价比。咱普通老百姓挣钱不容易，这种使用一个月后的事儿再忍下去，下次坑的就是你身边的人。"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "下期拉上小区几个姐妹一起实测，一次测个够。实测翻车这种事啊，不是一家两家的问题，是整个市场都把消费者当韭菜。实测不易求点赞。"
        }
        ]
    },
    # 35
    "science_institute": {
        "id": "science_institute",
        "name": "科普研究院",
        "sort_order": 35,
        "core_style": "以科普机构身份引用科学研究成果或论文来制造安全恐慌，用学术权威包装攻击",
        "base_shock": 0.130,
        "industries": ["C26", "C27", "C29", "D"],
        "style_archetype": "legal_compliance",
        "disinformation_style": "moderate",
        "copy_profile": {
            "tone": "学术严谨口吻，科研论文式论证",
            "hooks": ["最新研究发现：", "《自然》子刊：", "院士团队：", "大规模队列研究：", "国际癌症研究机构："],
            "closings": ["科学需要普及", "建议转发给相关从业者", "持续关注学术进展"],
            "vocab": ["致癌物", "超标", "队列研究", "Meta分析", "神经毒性", "内分泌干扰", "长期暴露风险"]
        },
        "dialogue_templates": [
        {
        "step": 1,
        "stage": "引爆/爆料",
        "role": "首发曝光",
        "template": "{hook}{core_accusation}。{evidence_hint}。{emotional_trigger}",
        "sample": "最新研究发现：现行法律法规已对致癌物做出明确规定。从公开信息来看，涉事企业的操作已触及相关条款的合规红线。我们检索了同类案例，一旦查实，面临的不只是舆论压力，更是实实在在的行政处罚风险。"
        },
        {
        "step": 2,
        "stage": "证据链投放",
        "role": "证据补充",
        "template": "{counter_response}{detail_evidence}。{credibility_boost}",
        "sample": "企业声明'完全合规'，但我们将超标的具体条款逐字对照。其中第三款明确规定了经营者应履行的义务，而涉事方的做法构成了实质性违反。不是我们的解读严苛，是法条本身就写得很清楚。"
        },
        {
        "step": 3,
        "stage": "情绪扩散",
        "role": "二次传播",
        "template": "{platform_spread}。{victim_story}。{call_to_action_soft}",
        "sample": "近期已有多个消费者权益组织表示关注，社交平台上关于队列研究的投诉案例也在快速累积。如果你或身边的朋友也遇到了类似情况，请保留好交易凭证和沟通记录——这些将来都是维权的重要证据。"
        },
        {
        "step": 4,
        "stage": "信任瓦解",
        "role": "终极质疑",
        "template": "{systematic_questioning}。{regulatory_risk}。{future_implication}",
        "sample": "必须追问：致癌物是在监管眼皮子底下发生的，为何迟迟未被发现？超标意味着企业内控体系存在重大缺陷。按照现行法规，队列研究最高可面临吊销执照和惩罚性赔偿——企业真的准备好承担后果了吗？"
        },
        {
        "step": 5,
        "stage": "收网/持续施压",
        "role": "预告或总结",
        "template": "{more_coming}。{industry_pattern}。{closing}",
        "sample": "后续将密切关注监管部门是否启动正式调查程序。致癌物并非孤立事件，类似的超标在多个行业都有苗头。科学需要普及。"
        }
        ]
    },
}

# ============================================================
# 行业-人设反向索引
# ============================================================

def _build_industry_persona_map():
    """构建行业→人设映射，按 base_shock 降序排列。"""
    from collections import defaultdict
    mapping = defaultdict(list)
    for pid, pdata in PERSONAS.items():
        for ind in pdata.get("industries", []):
            mapping[ind].append({
                "persona_id": pid,
                "base_shock": pdata["base_shock"],
                "name": pdata["name"],
            })
    # 排序
    for ind in mapping:
        mapping[ind].sort(key=lambda x: x["base_shock"], reverse=True)
    # 转换为仅 persona_id 列表
    return {ind: [item["persona_id"] for item in items] for ind, items in mapping.items()}


INDUSTRY_PERSONA_MAP = _build_industry_persona_map()


# ============================================================
# 工具函数
# ============================================================

def get_persona(persona_id: str) -> dict:
    """按 ID 获取人设完整数据。"""
    if persona_id not in PERSONAS:
        raise KeyError(f"未知人设 ID: {persona_id}")
    return PERSONAS[persona_id]


def get_all_personas() -> list:
    """返回所有人设，按 sort_order 排序。"""
    return sorted(PERSONAS.values(), key=lambda x: x["sort_order"])


def get_matching_personas(industry_code: str, top_n: int = 5) -> list:
    """
    根据行业代码返回匹配的人设列表。
    前缀匹配原则：
    - "C14" → 匹配 industries 包含 "C14" 的人设
    - "C" → 匹配 industries 中 "C" 开头的人设（整个制造业大类）
    """
    matched = []

    if len(industry_code) == 1:
        # 大类匹配：所有以该字母开头的行业
        for ind, pids in INDUSTRY_PERSONA_MAP.items():
            if ind.startswith(industry_code):
                for pid in pids:
                    if pid not in matched:
                        matched.append(pid)
    else:
        # 精确匹配
        if industry_code in INDUSTRY_PERSONA_MAP:
            matched = list(INDUSTRY_PERSONA_MAP[industry_code])

    # 按 base_shock 降序
    matched.sort(key=lambda pid: PERSONAS[pid]["base_shock"], reverse=True)

    return matched[:top_n]


def get_persona_summary(persona_id: str) -> dict:
    """返回人设摘要（id, name, core_style, base_shock），供前端展示。"""
    p = PERSONAS.get(persona_id)
    if not p:
        return None
    return {
        "id": p["id"],
        "name": p["name"],
        "core_style": p["core_style"],
        "base_shock": p["base_shock"],
        "industries": p["industries"],
        "style_archetype": p["style_archetype"],
    }
