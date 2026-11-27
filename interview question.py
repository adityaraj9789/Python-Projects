import math
angles=[0,30,45,60,90]
print(f"{'Angle':>5} | {'sin':>7} | {'cos':>7} | {'tan':>7}")
print("-"*32)
for angle in angles:
    rad = math.radians(angle)
    sin_val=round(math.sin(rad),4)
    cos_val=round(math.cos(rad),4)
    if angle== 90:
        tan_val="undefined"
    else:
        tan_val=round(math.tan(rad),4)
    print(f"{angle:5} | {sin_val:7} | {cos_val:7} | {tan_val:7}|")