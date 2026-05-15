#!/usr/bin/env python3
"""生成示例患者数据"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.data_simulator import DataSimulator


def main():
    sim = DataSimulator()
    patients = []

    for i in range(10):
        p = sim.generate_patient()
        patients.append({
            "patient_id": p.patient_id,
            "name": p.name,
            "age": p.age,
            "gender": p.gender,
            "main_diagnosis": p.main_diagnosis.code,
            "orders": [{"code": o.code, "name": o.name, "category": o.category, "cost": o.cost}
                      for o in p.orders]
        })

    output_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'sample_patients.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(patients, f, ensure_ascii=False, indent=2)

    print(f"生成 {len(patients)} 个示例患者: {output_path}")


if __name__ == "__main__":
    main()