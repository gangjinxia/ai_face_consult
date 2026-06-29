ai_face_consult/                # AI医美面诊工具项目根目录
├── assets/                     # 静态资源文件夹，存放模型、图片、字体等非代码资源
│   └── face_landmarker.task    # MediaPipe 468点人脸网格识别模型文件，人脸检测核心依赖
├── image/                      # 待检测原图存放目录，用户放入自拍/面诊人像图片
├── report_out/                 # 自动生成报告输出目录：标注图、TXT文字报告、打印PDF
├── config_const.py             # 全局常量配置文件：人脸关键点索引、模型路径、全局环境变量
├── utils.py                    # 通用工具函数库：中文绘图、图片保存、系统字体读取、文件处理工具
├── analyzer_core.py            # 核心算法业务类 BeautyFaceAnalyzer，所有人脸分析、肤质测算、报告生成逻辑
└── main.py                     # 程序入口启动文件，图片路径配置、调用分析、执行全套检测流程