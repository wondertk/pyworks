class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"안녕하세요, 저는 {self.name}입니다."

class Employee(Person):  # Person 클래스를 상속받음
    def __init__(self, name, employee_id):
        super().__init__(name)  # 부모 클래스의 생성자 호출
        self.employee_id = employee_id

    def introduce(self):
        parent_intro = super().introduce()  # 부모 클래스의 메서드 호출
        return f"{parent_intro} 제 사번은 {self.employee_id}입니다."

if __name__ == "__main__":
    employee = Employee("김상희", "E2026001")
    print(employee.introduce())