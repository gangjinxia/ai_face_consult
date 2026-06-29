import os
# 屏蔽MediaPipe日志
os.environ['GLOG_minloglevel'] = '2'

# 468人脸关键点索引
PTS_IDX = {
    "left_eye_left": 33, "left_eye_right": 133,
    "right_eye_left": 362, "right_eye_right": 263,
    "top_forehead": 10, "bottom_chin": 152,
    "left_cheek": 234, "right_cheek": 454,
    "nose_top": 1, "nose_bottom": 4,
    "lip_top": 0, "lip_bottom": 17,
    "left_jaw": 58, "right_jaw": 291,
    "brow_top": 9
}

# MediaPipe人脸检测器模型路径
MODEL_PATH = "assets/face_landmarker.task"