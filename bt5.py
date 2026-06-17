from abc import ABC, abstractmethod

inventory = []
class Equipment(ABC):

    @abstractmethod
    def calculate_total_damage(self):
        pass

class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level
    def calculate_total_damage(self):
        return self.base_damage + self.upgrade_level * 10
    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể so sánh giữa các trang bị!")
            return False
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp giữa các trang bị!")
            return None
        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + other.base_damage
        new_upgrade = self.upgrade_level + other.upgrade_level
        return Weapon(
            new_name,
            new_base_damage,
            new_upgrade
        )


class MagicMixin:

    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"{self.name} đang phát sáng!")


class MagicSword(Weapon, MagicMixin):

    def __init__(
            self,
            name,
            base_damage,
            upgrade_level,
            magic_power):

        Weapon.__init__(
            self,
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )

    def calculate_total_damage(self):

        return (
            self.base_damage
            + self.upgrade_level * 10
            + self.magic_power
        )


def show_inventory():

    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")

    if len(inventory) == 0:

        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc 3.")
        return

    print(
        f"{'STT':<6}"
        f"{'Tên vũ khí':<30}"
        f"{'Loại':<15}"
        f"{'Cấp':<8}"
        f"{'Sát thương tổng'}"
    )

    print("-" * 80)

    for i, item in enumerate(inventory, 1):

        weapon_type = type(item).__name__

        print(
            f"{i:<6}"
            f"{item.name:<30}"
            f"{weapon_type:<15}"
            f"{item.upgrade_level:<8}"
            f"{item.calculate_total_damage()}"
        )


def forge_weapon():

    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")

    name = input("Nhập tên vũ khí: ").title()

    base_damage = int(input("Nhập sát thương gốc: "))

    if base_damage <= 0:
        print("Giá trị phải lớn hơn 0!")
        return

    upgrade_level = int(input("Nhập cấp cường hóa: "))

    if upgrade_level <= 0:
        print("Giá trị phải lớn hơn 0!")
        return

    weapon = Weapon(
        name,
        base_damage,
        upgrade_level
    )

    inventory.append(weapon)

    print("\n>> Rèn vũ khí vật lý thành công!")

    print("Tên vũ khí:", weapon.name)
    print("Loại: Weapon")
    print("Cấp cường hóa:", weapon.upgrade_level)
    print("Sát thương tổng:",
          weapon.calculate_total_damage())


def forge_magic_sword():

    print("\n--- RÈN KIẾM MA THUẬT ---")

    name = input("Nhập tên kiếm ma thuật: ").title()

    base_damage = int(input("Nhập sát thương gốc: "))

    if base_damage <= 0:
        print("Giá trị phải lớn hơn 0!")
        return

    upgrade_level = int(input("Nhập cấp cường hóa: "))

    if upgrade_level <= 0:
        print("Giá trị phải lớn hơn 0!")
        return

    magic_power = int(input("Nhập sức mạnh phép thuật: "))

    if magic_power <= 0:
        print("Giá trị phải lớn hơn 0!")
        return

    sword = MagicSword(
        name,
        base_damage,
        upgrade_level,
        magic_power
    )

    inventory.append(sword)

    print("\n>> Rèn kiếm ma thuật thành công!")

    print("Tên vũ khí:", sword.name)
    print("Loại: MagicSword")
    print("Cấp cường hóa:", sword.upgrade_level)
    print("Sát thương gốc:", sword.base_damage)
    print("Sức mạnh phép thuật:", sword.magic_power)
    print("Sát thương tổng:",
          sword.calculate_total_damage())


def compare_weapon():

    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")

    if len(inventory) < 2:

        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return

    weapon1 = inventory[0]
    weapon2 = inventory[1]

    print("\nVũ khí thứ nhất:")

    print(
        f"{weapon1.name}"
        f" | Loại: {type(weapon1).__name__}"
        f" | Sát thương: "
        f"{weapon1.calculate_total_damage()}"
    )

    print("\nVũ khí thứ hai:")

    print(
        f"{weapon2.name}"
        f" | Loại: {type(weapon2).__name__}"
        f" | Sát thương: "
        f"{weapon2.calculate_total_damage()}"
    )

    if weapon1 > weapon2:

        print(
            f"\nKết quả: "
            f"{weapon1.name} mạnh hơn "
            f"{weapon2.name}."
        )

    elif weapon2 > weapon1:

        print(
            f"\nKết quả: "
            f"{weapon2.name} mạnh hơn "
            f"{weapon1.name}."
        )

    else:

        print(
            "\nKết quả: "
            "Hai vũ khí có sức mạnh ngang nhau."
        )


def fusion_weapon():

    print("\n--- DUNG HỢP VŨ KHÍ ---")

    if len(inventory) < 2:

        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return

    weapon1 = inventory[0]
    weapon2 = inventory[1]

    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")

    print(
        f"Vũ khí 1: {weapon1.name}"
        f" | Cấp: {weapon1.upgrade_level}"
        f" | Sát thương: "
        f"{weapon1.calculate_total_damage()}"
    )

    print(
        f"Vũ khí 2: {weapon2.name}"
        f" | Cấp: {weapon2.upgrade_level}"
        f" | Sát thương gốc: "
        f"{weapon2.base_damage}"
    )

    new_weapon = weapon1 + weapon2

    inventory.pop(0)
    inventory.pop(0)

    inventory.append(new_weapon)

    print("\n>> Dung hợp vũ khí thành công!")

    print(f"Vũ khí mới: {new_weapon.name}")

    print("Loại: Weapon")

    print("Cấp cường hóa:",
          new_weapon.upgrade_level)

    print("Sát thương tổng:",
          new_weapon.calculate_total_damage())


while True:

    print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS =====")
    print("1. Xem kho vũ khí & Sát thương tổng")
    print("2. Rèn Vũ khí Vật lý")
    print("3. Rèn Kiếm Ma Thuật")
    print("4. Thẩm định vũ khí")
    print("5. Dung hợp vũ khí")
    print("6. Thoát game")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        show_inventory()

    elif choice == "2":
        forge_weapon()

    elif choice == "3":
        forge_magic_sword()

    elif choice == "4":
        compare_weapon()

    elif choice == "5":
        fusion_weapon()

    elif choice == "6":

        print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
        break

    else:

        print("Lựa chọn không hợp lệ!")