print(" --- EMERGENCY TRIAGE SYSTEM -- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

# phân tích lỗi: khi người dùng nhập lớn hơn 120 thì tực ăn vào cái if đầu tiên mặc định cái còn lại bị bỏ qua
print(" --- EMERGENCY TRIAGE SYSTEM -- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống sửa

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 60:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
else:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
print("Triage process completed.")
