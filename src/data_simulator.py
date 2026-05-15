"""数据模拟层：生成模拟患者、诊断、医嘱数据"""
import random
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime, timedelta


@dataclass
class Diagnosis:
    """诊断"""
    code: str
    name: str
    is_main: bool
    is_complication: bool = False


@dataclass
class Order:
    """医嘱"""
    code: str
    name: str
    category: str
    dept: str
    cost: float


@dataclass
class Patient:
    """患者"""
    patient_id: str
    name: str
    age: int
    gender: str
    admission_date: datetime
    discharge_date: Optional[datetime] = None
    main_diagnosis: Diagnosis = None
    secondary_diagnoses: List[Diagnosis] = field(default_factory=list)
    orders: List[Order] = field(default_factory=list)


class DataSimulator:
    """数据模拟器"""

    MDC_CODES = {
        "MDCA": ["A01.0", "A02.0", "A09.0"],
        "MDCB": ["B02.0", "B05.0", "B15.0"],
        "MDCC": ["C01.0", "C18.0", "C34.0"],
        "MDCD": ["D12.0", "D50.0", "D64.0"],
        "MDCE": ["E10.0", "E11.0", "E14.0"],
        "MDCF": ["F10.0", "F20.0", "F32.0"],
        "MDCG": ["G40.0", "G45.0", "G50.0"],
        "MDCH": ["H10.0", "H25.0", "H65.0"],
        "MDCI": ["I10.0", "I21.0", "I48.0"],
        "MDCJ": ["J12.0", "J18.0", "J44.0"],
        "MDCK": ["K25.0", "K29.0", "K35.0", "K40.0"],
        "MDCL": ["L20.0", "L40.0", "L50.0"],
        "MDCM": ["M05.0", "M15.0", "M47.0"],
        "MDCN": ["N10.0", "N17.0", "N20.0"],
        "MDCO": ["O10.0", "O80.0"],
        "MDCP": ["P07.0", "P22.0"],
        "MDCQ": ["Q20.0", "Q65.0"],
        "MDCR": ["R10.0", "R50.0"],
        "MDCS": ["S02.0", "S72.0"],
        "MDCZ": ["Z00.0", "Z23.0"]
    }

    ORDER_CODES = {
        "medication": [
            ("A001", "头孢曲松 1g ivgtt", 25.0),
            ("A002", "奥美拉唑 40mg iv", 18.0),
            ("A003", "氯化钾 10ml ivgtt", 5.0),
            ("A004", "胰岛素 10U ih", 12.0),
            ("A005", "地塞米松 5mg iv", 8.0),
            ("A006", "吗啡 10mg im", 15.0),
            ("A007", "头孢哌酮 2g ivgtt", 35.0),
            ("A008", "左氧氟沙星 0.5g ivgtt", 28.0),
        ],
        "exam": [
            ("B001", "血常规", 20.0),
            ("B002", "肝功能全套", 80.0),
            ("B003", "肾功能全套", 75.0),
            ("B004", "电解质三项", 45.0),
            ("B005", "凝血功能", 90.0),
            ("B006", "心电图", 30.0),
            ("B007", "胸部CT", 350.0),
            ("B008", "腹部B超", 120.0),
        ],
        "procedure": [
            ("C001", "中心静脉穿刺置管", 180.0),
            ("C002", "导尿", 50.0),
            ("C003", "胃管置入", 40.0),
            ("C004", "胸腔穿刺", 200.0),
            ("C005", "腹腔穿刺", 180.0),
        ],
        "surgery": [
            ("D001", "阑尾切除术", 2500.0),
            ("D002", "胆囊切除术", 3200.0),
            ("D003", "结肠部分切除术", 4500.0),
            ("D004", "胃大切术", 4000.0),
            ("D005", "疝修补术", 2200.0),
        ]
    }

    def __init__(self, seed: int = 42):
        random.seed(seed)
        self.patient_counter = 0

    def generate_patient(self) -> Patient:
        """生成随机患者"""
        self.patient_counter += 1
        now = datetime.now()
        admission = now - timedelta(days=random.randint(1, 14))

        mdc_key = random.choice(list(self.MDC_CODES.keys()))
        diag_code = random.choice(self.MDC_CODES[mdc_key])

        patient = Patient(
            patient_id=f"P{self.patient_counter:05d}",
            name=f"患者{self.patient_counter}",
            age=random.randint(18, 85),
            gender=random.choice(["M", "F"]),
            admission_date=admission,
            main_diagnosis=Diagnosis(
                code=diag_code,
                name=f"疾病{diag_code}",
                is_main=True
            )
        )

        if random.random() < 0.4:
            comp_code = random.choice(self.MDC_CODES[random.choice(list(self.MDC_CODES.keys()))])
            patient.secondary_diagnoses.append(Diagnosis(
                code=comp_code,
                name=f"并发症{comp_code}",
                is_main=False,
                is_complication=True
            ))

        for category in ["medication", "exam", "procedure", "surgery"]:
            if random.random() < 0.7:
                num_orders = random.randint(1, 5)
                orders_in_cat = random.sample(self.ORDER_CODES[category],
                    min(num_orders, len(self.ORDER_CODES[category])))
                for code, name, cost in orders_in_cat:
                    patient.orders.append(Order(
                        code=code,
                        name=name,
                        category=category,
                        dept=random.choice(["内科", "外科", "ICU", "急诊"]),
                        cost=cost
                    ))

        return patient

    def generate_batch(self, n: int) -> List[Patient]:
        """生成n个患者"""
        return [self.generate_patient() for _ in range(n)]


if __name__ == "__main__":
    sim = DataSimulator()
    p = sim.generate_patient()
    print(f"患者ID: {p.patient_id}")
    print(f"主诊断: {p.main_diagnosis.code} {p.main_diagnosis.name}")
    print(f"医嘱数量: {len(p.orders)}")
    print("数据模拟器验证通过")