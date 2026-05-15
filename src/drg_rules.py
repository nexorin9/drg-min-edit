"""DRG规则逆向建模"""
from typing import List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class DRGGroup:
    """DRG分组"""
    code: str
    name: str
    weight: float
    mdc: str
    required_ops: List[str]
    excluded_ops: List[str]
    min_age: int = 0
    max_age: int = 100


class DRGRuleEngine:
    """DRG规则引擎（简化版）"""

    DRG_GROUPS = {
        "FR11": DRGGroup("FR11", "小肠手术伴严重并发症", 5.5, "MDCK", ["C004", "C005"], []),
        "FR12": DRGGroup("FR12", "小肠手术不伴严重并发症", 4.2, "MDCK", ["C004", "C005"], []),
        "FR19": DRGGroup("FR19", "阑尾切除术伴严重并发症", 4.8, "MDCK", ["D001"], []),
        "FR29": DRGGroup("FR29", "阑尾切除术不伴严重并发症", 3.5, "MDCK", ["D001"], []),
        "FF11": DRGGroup("FF11", "心脏手术伴严重并发症", 8.5, "MDCI", ["D002", "D003"], []),
        "FF19": DRGGroup("FF19", "心脏手术不伴严重并发症", 6.5, "MDCI", ["D002", "D003"], []),
        "FJ11": DRGGroup("FJ11", "血管介入伴严重并发症", 7.0, "MDCI", ["C001"], []),
        "ER11": DRGGroup("ER11", "呼吸系统手术伴严重并发症", 5.0, "MDCJ", ["C004"], []),
        "ER19": DRGGroup("ER19", "呼吸系统手术不伴严重并发症", 3.8, "MDCJ", ["C004"], []),
        "BB11": DRGGroup("BB11", "神经系统手术伴严重并发症", 6.5, "MDCG", ["C001", "D005"], []),
        "BB19": DRGGroup("BB19", "神经系统手术不伴严重并发症", 5.0, "MDCG", ["C001", "D005"], []),
        "KJ11": DRGGroup("KJ11", "内分泌手术伴严重并发症", 4.5, "MDCE", ["D004"], []),
        "KJ19": DRGGroup("KJ19", "内分泌手术不伴严重并发症", 3.2, "MDCE", ["D004"], []),
        "IC11": DRGGroup("IC11", "骨骼手术伴严重并发症", 5.5, "MDCM", ["D005"], []),
        "IC19": DRGGroup("IC19", "骨骼手术不伴严重并发症", 4.0, "MDCM", ["D005"], []),
    }

    ORDER_OP_MAP = {
        "D001": "MDCK", "D002": "MDCI", "D003": "MDCI",
        "D004": "MDCE", "D005": "MDCM",
        "C001": "MDCI", "C004": "MDCJ", "C005": "MDCK",
    }

    def get_mdc_from_orders(self, order_codes: List[str]) -> Optional[str]:
        """从医嘱推断MDC"""
        mdcs = set()
        for code in order_codes:
            if code in self.ORDER_OP_MAP:
                mdcs.add(self.ORDER_OP_MAP[code])
        if len(mdcs) == 1:
            return list(mdcs)[0]
        return None

    def get_compatible_drgs(self, patient: 'Patient') -> List[DRGGroup]:
        """获取与患者医嘱兼容的DRG列表"""
        mdc = self.get_mdc_from_orders([o.code for o in patient.orders])
        if not mdc:
            return list(self.DRG_GROUPS.values())

        compatible = []
        for drg in self.DRG_GROUPS.values():
            if drg.mdc == mdc and drg.min_age <= patient.age <= drg.max_age:
                compatible.append(drg)
        return compatible

    def classify_patient(self, patient: 'Patient') -> Optional[DRGGroup]:
        """对患者进行DRG分类"""
        compatible = self.get_compatible_drgs(patient)
        if not compatible:
            return None

        order_codes = set(o.code for o in patient.orders)

        for drg in sorted(compatible, key=lambda x: -x.weight):
            if drg.required_ops and any(op in order_codes for op in drg.required_ops):
                return drg

        return compatible[0] if compatible else None

    def get_required_changes(self, patient: 'Patient', target_drg: DRGGroup) -> Tuple[List[str], List[str]]:
        """获取将患者分类到目标DRG所需的改动"""
        order_codes = set(o.code for o in patient.orders)
        to_add = [op for op in target_drg.required_ops if op not in order_codes]
        to_remove = [op for op in target_drg.excluded_ops if op in order_codes]
        return to_remove, to_add


if __name__ == "__main__":
    from data_simulator import DataSimulator
    engine = DRGRuleEngine()
    sim = DataSimulator()
    p = sim.generate_patient()
    print(f"患者: {p.patient_id}, 年龄: {p.age}")
    print(f"主诊断: {p.main_diagnosis.code}")
    print(f"医嘱: {[o.code for o in p.orders]}")
    drg = engine.classify_patient(p)
    if drg:
        print(f"当前DRG: {drg.code} {drg.name}")
    else:
        print("无法分类")