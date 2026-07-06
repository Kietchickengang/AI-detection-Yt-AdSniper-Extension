import cv2
from ultralytics import YOLO

my_model = YOLO("../weights/best.pt")
test_img_src = "./test_img/test_no_1.png"
expected_ACC = 0.4

results = my_model(test_img_src, conf = expected_ACC)

for result in results:
    boxes = result.boxes
    if boxes:
        for box in boxes:
            X_axis = float(box.xywh[0][0])
            Y_axis = float(box.xywh[0][1])
            
            print(f"[+] Found:\n\tX = {X_axis:.5f}\n\tY = {Y_axis:.5f}")
    else:
        print("[-] No found")

annotated_frame = results[0].plot()
output_window_name = "Skip-ad button detected"

cv2.namedWindow(output_window_name, cv2.WINDOW_NORMAL)
cv2.imshow(output_window_name, annotated_frame)

print("[!] Press any button to exit")

cv2.waitKey(0)
cv2.destroyAllWindows()