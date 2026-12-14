from ultralytics import YOLO

model = YOLO("yolo26n.pt")
results = model("https://ultralytics.com/images/zidane.jpg")

result = results[0]

for box in result.boxes:
    name = result.names[int(box.cls)]
    conf = float(box.conf)
    x1 , x2 , y1 , y2 = box.xyxy[0].tolist()
    print(f"{name : >8} {conf : .2f} ({x1 : 0f} {y1 : 0f}) -> ({x2 : 0f} {y2 : 0f})" )

result.save("bus_annotated1.jpg")