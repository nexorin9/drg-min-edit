"""结果解释器 - 将求解器输出转换为可读建议"""
from typing import List
from dataclasses import dataclass


@dataclass
class OrderInfo:
    code: str
    name: str
    category: str
    cost: float


@dataclass
class ChangeSuggestion:
    action: str
    order_code: str
    order_name: str
    reason: str
    cost_impact: float


class Interpreter:
    """结果解释器"""

    ORDER_NAME_MAP = {
        "D001": ("阑尾切除术", "surgery"),
        "D002": ("胆囊切除术", "surgery"),
        "D003": ("结肠部分切除术", "surgery"),
        "D004": ("胃大切术", "surgery"),
        "D005": ("疝修补术", "surgery"),
        "C001": ("中心静脉穿刺置管", "procedure"),
        "C002": ("导尿", "procedure"),
        "C003": ("胃管置入", "procedure"),
        "C004": ("胸腔穿刺", "procedure"),
        "C005": ("腹腔穿刺", "procedure"),
        "B001": ("血常规", "exam"),
        "B002": ("肝功能全套", "exam"),
        "B003": ("肾功能全套", "exam"),
        "B004": ("电解质三项", "exam"),
        "B005": ("凝血功能", "exam"),
        "B006": ("心电图", "exam"),
        "B007": ("胸部CT", "exam"),
        "B008": ("腹部B超", "exam"),
        "A001": ("头孢曲松 1g ivgtt", "medication"),
        "A002": ("奥美拉唑 40mg iv", "medication"),
        "A003": ("氯化钾 10ml ivgtt", "medication"),
        "A004": ("胰岛素 10U ih", "medication"),
        "A005": ("地塞米松 5mg iv", "medication"),
        "A006": ("吗啡 10mg im", "medication"),
        "A007": ("头孢哌酮 2g ivgtt", "medication"),
        "A008": ("左氧氟沙星 0.5g ivgtt", "medication"),
    }

    ORDER_COST_MAP = {
        "D001": 2500.0, "D002": 3200.0, "D003": 4500.0,
        "D004": 4000.0, "D005": 2200.0,
        "C001": 180.0, "C002": 50.0, "C003": 40.0,
        "C004": 200.0, "C005": 180.0,
        "B001": 20.0, "B002": 80.0, "B003": 75.0,
        "B004": 45.0, "B005": 90.0, "B006": 30.0,
        "B007": 350.0, "B008": 120.0,
        "A001": 25.0, "A002": 18.0, "A003": 5.0,
        "A004": 12.0, "A005": 8.0, "A006": 15.0,
        "A007": 35.0, "A008": 28.0,
    }

    def get_order_info(self, code: str) -> OrderInfo:
        name, cat = self.ORDER_NAME_MAP.get(code, (code, "other"))
        cost = self.ORDER_COST_MAP.get(code, 0.0)
        return OrderInfo(code=code, name=name, category=cat, cost=cost)

    def interpret_removal(self, code: str, reason: str = "") -> ChangeSuggestion:
        info = self.get_order_info(code)
        if not reason:
            reason = "该医嘱与目标DRG分组不兼容"
        return ChangeSuggestion(
            action="remove",
            order_code=code,
            order_name=info.name,
            reason=reason,
            cost_impact=-info.cost
        )

    def interpret_addition(self, code: str, reason: str = "") -> ChangeSuggestion:
        info = self.get_order_info(code)
        if not reason:
            reason = "该医嘱是目标DRG分组的必需操作"
        return ChangeSuggestion(
            action="add",
            order_code=code,
            order_name=info.name,
            reason=reason,
            cost_impact=info.cost
        )

    def interpret_change_list(self, to_remove: List[str], to_add: List[str], target_drg_code: str) -> List[ChangeSuggestion]:
        suggestions = []
        for code in to_remove:
            suggestions.append(self.interpret_removal(code, f"移除以匹配DRG {target_drg_code}分组条件"))
        for code in to_add:
            suggestions.append(self.interpret_addition(code, f"添加以满足DRG {target_drg_code}分组要求"))
        return suggestions


if __name__ == "__main__":
    interp = Interpreter()
    result = interp.interpret_change_list(["A007"], ["D001"], "FR19")
    for s in result:
        print(f"[{s.action.upper()}] {s.order_name}: {s.reason}")