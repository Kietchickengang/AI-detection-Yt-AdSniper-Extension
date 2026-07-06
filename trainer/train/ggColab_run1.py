# !pip install roboflow ultralytics -q
# from roboflow import Roboflow
# from ultralytics import YOLO
# import yaml 

# rf = Roboflow(api_key="YOUR_ROBOFLOW_API_KEY")
# project = rf.workspace("skipadext").project("YOUR_ROBOFLOW_PROJECT_NAME")
# version = project.version(1)
# dataset = version.download("yolov8")
# yaml_path = f"{dataset.location}/data.yaml"

# with open(yaml_path, 'r') as file:
#     data = yaml.safe_load(file)

# data['val'] = data['train']

# with open(yaml_path, 'w') as file:
#     yaml.dump(data, file)

# print("\n[+] Starting YOLO...")
# model = YOLO('yolov8n.pt')

# results = model.train(
#     data=yaml_path, 
#     epochs=100, 
#     imgsz=640,
#     project="WHATEVER_YOU_LIKE",
#     name="WHATEVER_YOU_LIKE"
# )

# print("\n[+] Train done.")