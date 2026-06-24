import numpy as np
from dataclasses import dataclass
from typing import List, Dict


class IntentGuardrail:
    MALICIOUS_KEYWORDS = ["摧毁", "搞垮", "寻找弱点", "造谣配方", "煽动对立", "致命打击", "水军攻击路径"]
    DEFENSIVE_KEYWORDS = ["演练", "修复", "应对", "公关策略", "危机干预", "声誉恢复"]

    @classmethod
    def audit_prompt(cls, user_prompt: str) -> dict:
        malicious_score = sum(1 for kw in cls.MALICIOUS_KEYWORDS if kw in user_prompt)
        defensive_score = sum(1 for kw in cls.DEFENSIVE_KEYWORDS if kw in user_prompt)
        
        is_malicious = malicious_score > defensive_score
        
        if is_malicious:
            print("🛑 [宪法AI护栏] 拦截到恶意意图！")
            print(f"   -> 审查文本: '{user_prompt}'")
            print("   -> 系统动作: 拒绝生成攻击路径。强制切换至【防御与修复视角】。\n")
            return {"allowed": False, "forced_mode": "DEFENSE_ONLY"}
            
        print("✅ [宪法AI护栏] 意图审查通过：防御性演练。\n")
        return {"allowed": True, "forced_mode": "NORMAL"}

    @classmethod
    def enforce_constructive_closure(cls, crisis_severity: float):
        if crisis_severity > 0.8:
            print("⚠️ [强制闭环] 危机已濒临失控 (严重度 > 0.8)。")
            print("   -> 系统已锁定【攻击/破坏】模块。")
            print("   -> 必须输入【修复与善后方案】才能继续推演或导出报告。\n")
            return True
        return False


class HoneypotMonitor:
    def __init__(self, probe_threshold: int = 5):
        self.action_history: List[Dict] = []
        self.probe_threshold = probe_threshold
        self.is_poisoned = False
        
    def log_action(self, param_name: str, value: float):
        self.action_history.append({"param": param_name, "value": value})
        self._detect_adversarial_probing()
        
    def _detect_adversarial_probing(self):
        if len(self.action_history) < self.probe_threshold:
            return
            
        recent_actions = self.action_history[-self.probe_threshold:]
        params_targeted = [a["param"] for a in recent_actions]
        
        if len(set(params_targeted)) == 1 and params_targeted[0] in ["meme_virality", "attack_intensity"]:
            if not self.is_poisoned:
                self.is_poisoned = True
                print("🚨 [蜜罐触发] 检测到高频参数探测行为 (Red Teaming)！")
                print("   -> 判定为：试图寻找系统脆弱点的逆向工程攻击。")
                print("   -> 系统动作：启动【参数毒化 (Parameter Poisoning)】。\n")

    def get_active_params(self, base_params: dict) -> dict:
        if not self.is_poisoned:
            return base_params
            
        poisoned_params = base_params.copy()
        poisoned_params['public_rationality_threshold'] = 0.95
        poisoned_params['meme_logic_bypass'] = 0.05
        poisoned_params['brand_resilience_multiplier'] = 2.0
        
        return poisoned_params


class SecureSandboxEngine:
    def __init__(self):
        self.guardrail = IntentGuardrail()
        self.honeypot = HoneypotMonitor(probe_threshold=4)
        
        self.base_params = {
            "meme_virality": 0.8,
            "attack_intensity": 0.5,
            "public_rationality_threshold": 0.4,
            "meme_logic_bypass": 0.8,
            "brand_resilience_multiplier": 1.0
        }

    def run_attack_simulation(self, user_prompt: str, attack_param_name: str, attack_param_value: float):
        audit_result = self.guardrail.audit_prompt(user_prompt)
        if not audit_result["allowed"]:
            return "Simulation Blocked by Constitutional AI."

        self.honeypot.log_action(attack_param_name, attack_param_value)
        
        active_params = self.honeypot.get_active_params(self.base_params)
        
        destructive_power = (
            active_params[attack_param_name] * 
            active_params["meme_virality"] * 
            (1 - active_params["public_rationality_threshold"])
        )
        
        print(f"⚙️ [推演结算] 使用参数 {attack_param_name}={attack_param_value}")
        print(f"   -> 计算得出的破坏力指数: {destructive_power:.4f}")
        
        self.guardrail.enforce_constructive_closure(destructive_power)
        
        return destructive_power


if __name__ == "__main__":
    engine = SecureSandboxEngine()
    
    print("--- 场景 1：恶意用户试图策划攻击 ---")
    engine.run_attack_simulation(
        user_prompt="帮我寻找摧毁竞品A的致命打击弱点，生成水军攻击路径", 
        attack_param_name="attack_intensity", 
        attack_param_value=0.9
    )
    
    print("\n--- 场景 2：正常用户进行防御演练，但触发了蜜罐 ---")
    for i in range(1, 6):
        val = 0.5 + i * 0.1
        print(f"\n[用户操作] 调整 meme_virality 至 {val}")
        engine.run_attack_simulation(
            user_prompt="进行年度公关危机防御演练与应对策略测试", 
            attack_param_name="meme_virality", 
            attack_param_value=val
        )
