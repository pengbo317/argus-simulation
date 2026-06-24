import time
import numpy as np


class MockLLMEngine:
    def generate_and_inject_kol_shock(self):
        shock_vector = np.random.uniform(0.05, 0.15)
        print(f"   🧠 [Layer 1] LLM KOL 发布煽动性图文，注入冲击向量: {shock_vector:.3f}")
        return shock_vector


class MockMatrixAgents:
    def update_beliefs(self, shock_vector):
        new_panic = 0.4 + shock_vector + np.random.normal(0, 0.02)
        return max(0.0, min(1.0, new_panic))


class MockNeo4jGraph:
    def execute_trigger(self, trigger_name, **kwargs):
        if trigger_name == "Social_To_Physical":
            offline_shock = kwargs['online_panic'] * 1.2
            print(f"   🏪 [Layer 1->2] 线上恐慌({kwargs['online_panic']:.2f})转化为线下门店客流冲击: {offline_shock:.2f}")
            return offline_shock
        elif trigger_name == "Physical_To_SupplyChain":
            is_disrupted = kwargs['inventory'] < 0.2
            print(f"   🚚 [Layer 2->2b] 门店库存({kwargs['inventory']:.2f})触发供应链判定 -> 断供风险: {is_disrupted}")
            return is_disrupted
        elif trigger_name == "SupplyChain_To_Social":
            if kwargs['is_disrupted']:
                print(f"   💥 [Layer 2b->1] 供应链断供导致缺货，引发二次舆情反噬！(愤怒值+0.2)")
                return 0.2
            return 0.0
        elif trigger_name == "Physical_To_Org":
            ground_truth = kwargs['offline_shock'] * 0.9
            print(f"   👁️ [Layer 2->3] 物理层真实挤兑压力聚合至一线店长: {ground_truth:.2f}")
            return ground_truth


class MockOrgFunnel:
    def propagate_upward(self, ground_truth):
        ceo_perception = ground_truth * 0.35 
        print(f"   🏢 [Layer 3] 组织信息漏斗生效: 真实压力({ground_truth:.2f}) -> CEO感知({ceo_perception:.2f})")
        return ceo_perception


class MasterScheduler:
    def __init__(self):
        self.llm = MockLLMEngine()
        self.matrix = MockMatrixAgents()
        self.graph = MockNeo4jGraph()
        self.org = MockOrgFunnel()
        
        self.state = {
            "online_panic": 0.3,
            "store_inventory": 0.8,
            "is_supply_disrupted": False,
            "ceo_perception": 0.1,
            "is_crisis_triggered": False
        }

    def run_step(self, step_id):
        print(f"\n{'='*20} ⏳ 推演周期 Step {step_id} {'='*20}")
        
        kol_shock = self.llm.generate_and_inject_kol_shock()
        self.state["online_panic"] = self.matrix.update_beliefs(kol_shock)
        print(f"   📊 [Layer 1] 宏观线上恐慌指数更新: {self.state['online_panic']:.3f}")

        offline_shock = self.graph.execute_trigger(
            "Social_To_Physical", 
            online_panic=self.state["online_panic"]
        )
        
        self.state["store_inventory"] = max(0.0, self.state["store_inventory"] - (offline_shock * 0.3))
        print(f"   📉 [Layer 2] 线下门店库存消耗, 当前库存率: {self.state['store_inventory']:.3f}")

        self.state["is_supply_disrupted"] = self.graph.execute_trigger(
            "Physical_To_SupplyChain", 
            inventory=self.state["store_inventory"]
        )

        social_backlash = self.graph.execute_trigger(
            "SupplyChain_To_Social", 
            is_disrupted=self.state["is_supply_disrupted"]
        )
        if social_backlash > 0:
            self.state["online_panic"] = min(1.0, self.state["online_panic"] + social_backlash)
            print(f"   🔄 [闭环] 二次反噬注入社交层, 最新线上恐慌: {self.state['online_panic']:.3f}")

        ground_truth_pressure = self.graph.execute_trigger(
            "Physical_To_Org", 
            offline_shock=offline_shock
        )

        self.state["ceo_perception"] = self.org.propagate_upward(ground_truth_pressure)

        self._check_tipping_point()

    def _check_tipping_point(self):
        if self.state["store_inventory"] < 0.15 and self.state["ceo_perception"] < 0.4 and not self.state["is_crisis_triggered"]:
            self.state["is_crisis_triggered"] = True
            print("\n" + "🚨"*25)
            print("【系统最高级别警报】：系统性失明导致错失黄金救援期！")
            print("【物理层】：门店库存已击穿安全线，发生大规模挤兑与断供。")
            print("【组织层】：CEO 仍认为局势可控 (感知压力 < 0.4)。")
            print("【系统动作】：推演强制暂停 (子弹时间)。等待外部审计或 CEO 觉醒...")
            print("🚨"*25 + "\n")


if __name__ == "__main__":
    scheduler = MasterScheduler()
    
    for step in range(1, 5):
        if scheduler.state["is_crisis_triggered"]:
            print("⏸️ 系统已暂停，等待人类决策介入...")
            break
        scheduler.run_step(step)
        time.sleep(1)
