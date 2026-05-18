import io
import base64
import matplotlib.pyplot as plt
from models import CodParent, CodFry, BreedingRecord

class CodTraceModule:
    @staticmethod
    def get_parent_tree(db, fry_code: str):
        fry = db.query(CodFry).filter(CodFry.fry_code == fry_code).first()
        if not fry:
            # 返回模拟数据
            return {
                "fry": {"code": fry_code, "name": "银鳕鱼苗"},
                "father": {"code": "COD-F-2026001", "source": "南极海域", "score": 96.2},
                "mother": {"code": "COD-M-2026001", "source": "南极海域", "score": 95.8},
                "grandpa_f": {"code": "COD-F-2025001", "source": "野生原种"},
                "grandma_f": {"code": "COD-F-2025002", "source": "野生原种"},
                "grandpa_m": {"code": "COD-M-2025001", "source": "野生原种"},
                "grandma_m": {"code": "COD-M-2025002", "source": "野生原种"},
            }
        # 真实数据逻辑可在这里扩展
        return {}

    @staticmethod
    def get_all_parents():
        return [
            {"id":1, "code":"COD-F-2026001", "gender":"雄性", "source":"南极海域", "length":128, "weight":26.5, "health":96.2, "birth":"2026-01-10"},
            {"id":2, "code":"COD-M-2026001", "gender":"雌性", "source":"南极海域", "length":132, "weight":29.3, "health":95.8, "birth":"2026-01-12"},
            {"id":3, "code":"COD-F-2026002", "gender":"雄性", "source":"人工选育", "length":119, "weight":24.1, "health":92.5, "birth":"2026-02-01"},
        ]

class VisualModule:
    @staticmethod
    def growth_curve(fry_id):
        plt.switch_backend("AGG")
        plt.rcParams["font.sans-serif"] = ["SimHei"]
        plt.rcParams["axes.unicode_minus"] = False
        fig, ax1 = plt.subplots(figsize=(8,4))
        x = [1,30,60,90,120,150,180]
        length = [5.2, 18.5, 36.8, 58.2, 79.5, 96.8, 112.3]
        weight = [1.2, 4.8, 12.5, 26.3, 48.6, 72.2, 98.8]
        ax1.plot(x, length, '#1890ff', linewidth=2, label="体长(cm)")
        ax1.set_ylabel("体长", color='#1890ff')
        ax2 = ax1.twinx()
        ax2.plot(x, weight, '#52c41a', linewidth=2, linestyle='--', label="体重(kg)")
        ax2.set_ylabel("体重", color='#52c41a')
        plt.title(f"银鳕鱼苗{fry_id}生长曲线")
        plt.tight_layout()
        buf = io.BytesIO()
        plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
        buf.seek(0)
        img = base64.b64encode(buf.read()).decode()
        plt.close()
        return img