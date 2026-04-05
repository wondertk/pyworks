import random
import time

def start_game():
    # 1부터 100 사이의 무작위 숫자 생성
    target_number = random.randint(1, 100)
    attempts = 0
    
    print("✨ 숫자 맞추기 게임을 시작합니다! (1~100)")
    print("---------------------------------------")
    
    # 게임 시작 시간 기록
    start_time = time.time()
    
    while True:
        try:
            # 사용자 입력 받기
            guess = int(input("숫자를 입력하세요: "))
            attempts += 1
            
            # 숫자 비교 로직
            if guess < target_number:
                print("▲ 더 큰 숫자입니다!")
            elif guess > target_number:
                print("▼ 더 작은 숫자입니다!")
            else:
                # 정답을 맞췄을 때 시간 계산
                end_time = time.time()
                elapsed_time = end_time - start_time
                
                print(f"\n🎉 정답입니다! ({attempts}번 만에 맞추셨네요!)")
                print(f"⏱️ 총 소요 시간: {elapsed_time:.2f}초")
                break
                
        except ValueError:
            print("❌ 숫자가 아닌 값을 입력하셨어요. 다시 입력해주세요.")

if __name__ == "__main__":
    start_game()