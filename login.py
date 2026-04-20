member=[]
while True:
    name=str(input("กรุณาลงชื่อเพื่อเข้าระบบ (exit เพื่อออกจากโปรแกรม) : ")).lower()
    if name=="exit":
        print("เสียใจจริงๆที่คุณเลิกเล่นอย่าลืมกลับมาหากันใหม่นะ (┬┬﹏┬┬)")
        break

    if name in member:
        print(f"เริ่มเล่นเกมกัน {name}")
    else :
        print(f"ไม่พบรายชื่อ {name}")
        print("คุณต้องลงทะเบียนก่อน\n")
        print("กรุณาใส่ชื่อสมาชิกทั้งหมด หรือ end เพื่อออกจากการลงทะเบียน")

        while True:
            names=str(input("ชื่อที่ต้องการลงทะเบียน :")).lower()
            if names=="end":
                print("ขอบคุณที่ลงทะเบียนขอให้สนุกกับเกมส์ขของเรา")
                break
            if names in member:
                print(f"{names} ชื่อซ้ำ")
            else:
                member.append(names)
        print(member)


