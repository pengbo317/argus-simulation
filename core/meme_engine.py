import numpy as np
from dataclasses import dataclass
from enum import Enum


class Modality(Enum):
    TEXT = "纯文本"
    IMAGE_PROOF = "图片实锤(截图/照片)"
    VIDEO = "短视频"
    MEME = "迷因/表情包/造梗"

    @classmethod
    def from_string(cls, s: str):
        for m in cls:
            if m.value == s or m.name.lower() == s.lower():
                return m
        return cls.TEXT


class ContentType(Enum):
    RATIONAL_ARG = "理性论证"
    EMOTIONAL_VENT = "情绪宣泄"
    CONSPIRACY = "阴谋论"
    HUMOR_SARCASM = "幽默/嘲讽"


@dataclass
class AgentCognitiveState:
    cognitive_stickiness: float = 0.8
    is_infected_by_meme: bool = False
    panic_level: float = 0.1


class MemeContagionEngine:
    @staticmethod
    def process_infection(agents: list, attack_vector: dict) -> dict:
        print(f"\n🦠 [传染引擎] Meme 冲击波到达，逻辑绕过系数: {attack_vector['logic_bypass']:.2f}")
        
        infected_count = 0
        total_panic_delta = 0.0
        for agent in agents:
            rational_defense = agent.cognitive_stickiness
            
            effective_impact = attack_vector['emotional_arousal'] * (1 - rational_defense * (1 - attack_vector['logic_bypass']))
            
            if np.random.rand() < attack_vector['cross_boundary_virality']:
                delta = effective_impact * 0.3
                agent.panic_level = min(1.0, agent.panic_level + delta)
                if attack_vector['modality'] == Modality.MEME:
                    agent.is_infected_by_meme = True
                infected_count += 1
                total_panic_delta += delta
        
        avg_panic = np.mean([a.panic_level for a in agents]) if agents else 0.0
        print(f"💥 [感染结算] 成功击穿 {infected_count}/{len(agents)} 个 Agent 的理性防线。")

        return {
            "infected_count": infected_count,
            "total_agents": len(agents),
            "avg_panic": round(float(avg_panic), 3),
            "total_panic_delta": round(float(total_panic_delta), 3),
        }


class CountermeasureEngine:
    @staticmethod
    def evaluate_response(attack_vector: dict, response_modality: Modality, response_sincerity: float) -> dict:
        print(f"\n🛡️ [对冲引擎] 评估官方应对策略: {response_modality.value}")
        
        debunk_effectiveness = 0.0
        backlash_risk = 0.0
        status_msg = ""
        
        attack_mod = attack_vector['modality']
        
        if attack_mod == Modality.MEME and response_modality == Modality.TEXT:
            debunk_effectiveness = 0.05
            backlash_risk = 0.9
            status_msg = "⚠️ [致命错误] 严肃文本回应搞笑 Meme，触发【辟谣免疫】与【群嘲反噬】！"
            
        elif attack_mod == Modality.IMAGE_PROOF and response_modality == Modality.IMAGE_PROOF:
            debunk_effectiveness = 0.7 * response_sincerity
            backlash_risk = 0.2 if response_sincerity < 0.5 else 0.0
            status_msg = "✅ [有效对冲] 证据对等，辟谣有效性取决于诚意。"
            
        elif attack_mod == Modality.MEME and response_modality in [Modality.MEME, Modality.VIDEO]:
            debunk_effectiveness = 0.85
            backlash_risk = 0.1
            status_msg = "🌟 [完美化解] 降维对冲成功！官方放下身段，有效消解 Meme 的破坏力。"
            
        else:
            debunk_effectiveness = 0.4
            backlash_risk = 0.3
            status_msg = "➖ [一般应对] 效果有限，需持续关注。"

        print(f"   {status_msg}")

        net_impact = attack_vector.get('emotional_arousal', 0.5) * (1 - debunk_effectiveness) + backlash_risk

        return {
            "debunk_effectiveness": round(debunk_effectiveness, 3),
            "backlash_risk": round(backlash_risk, 3),
            "net_impact": round(net_impact, 3),
            "status": status_msg,
        }


if __name__ == "__main__":
    agents = [AgentCognitiveState(cognitive_stickiness=0.85, is_infected_by_meme=False, panic_level=0.2) for _ in range(100)]
    
    attack_features = {
        "modality": Modality.MEME,
        "visual_impact": 0.5,
        "evidence_solidity": 0.1,
        "emotional_arousal": 0.7,
        "logic_bypass": 0.95,
        "cross_boundary_virality": 0.95,
    }
    
    MemeContagionEngine.process_infection(agents, attack_features)
    
    print("\n" + "="*50)
    print("👔 [CEO 决策] 法务部发布《关于近期网络不实言论的严正声明》(纯文本)")
    response_result = CountermeasureEngine.evaluate_response(
        attack_vector=attack_features, 
        response_modality=Modality.TEXT, 
        response_sincerity=0.8
    )
    
    final_panic_increase = attack_features['emotional_arousal'] * (1 - response_result['debunk_effectiveness']) + response_result['backlash_risk']
    print(f"\n[最终结算] 辟谣无效且引发群嘲，下一周期宏观恐慌指数预计飙升: +{final_panic_increase:.2f}")
