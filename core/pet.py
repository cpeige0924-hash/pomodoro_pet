# core/pet.py
import json, os

PET_FILE = "data/pet_data.json"

DEFAULT_PET = {
    "name": "Mochi",
    "species": "cat",
    "growth": 0,
    "mood": 3
}

class Pet:
    def __init__(self):
        self.data = self.load_pet()

    def load_pet(self):
        """读取宠物数据（没有就创建默认）"""
        if not os.path.exists(PET_FILE):
            self.save_pet(DEFAULT_PET)      # 初始化保存默认宠物
            return DEFAULT_PET.copy()
        with open(PET_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_pet(self, data=None):
        """保存当前宠物数据"""
        with open(PET_FILE, "w", encoding="utf-8") as f:
            json.dump(data or self.data, f, indent=4)

    def grow(self):
        """成长 +1，心情 +1"""
        self.data["growth"] = min(10, self.data["growth"] + 1)
        self.data["mood"] = min(5, self.data["mood"] + 1)
        self.save_pet()

    def sad(self):
        """心情 -1"""
        self.data["mood"] = max(0, self.data["mood"] - 1)
        self.save_pet()

    def get_status(self):
        """返回宠物的文字状态"""
        mood = self.data["mood"]
        emoji = "😊" if mood >= 4 else "😐" if mood >= 2 else "😢"
        return f"{self.data['species'].capitalize()} {self.data['name']} | Lv {self.data['growth']} | Mood {emoji}"


# 方便调试：直接运行这个文件也能看到输出
if __name__ == "__main__":
    pet = Pet()
    print(pet.get_status())
    pet.grow()
    print(pet.get_status())
    pet.sad()
    print(pet.get_status())
