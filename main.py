import os

import cv2
from analyzer_core import BeautyFaceAnalyzer

def run_analyse(image_path: str):
    image = cv2.imread(image_path)
    if image is None:
        print(f"图片读取失败：{image_path}，请检查路径")
        return
    analyzer = BeautyFaceAnalyzer(image)
    if not analyzer.detect_face_mesh():
        print("未检测到人脸，请使用清晰正面人像")
        return

    print("===== AI医美面诊分析报告 =====")
    res1 = analyzer.calc_three_court_five_eye()
    res2 = analyzer.calc_symmetry_score()
    res3 = analyzer.skin_region_analysis()
    res4 = analyzer.calc_eye_nose_lip()
    res5 = analyzer.calc_face_shape()
    res6 = analyzer.calc_aging_depression()
    res7 = analyzer.calc_total_beauty_score()

    print("三庭五眼：", res1)
    print("面部对称：", res2)
    print("皮肤检测：", res3)
    print("五官比例数据：", res4)
    print("脸型分析：", res5)
    print("衰老松弛纹路检测：", res6)
    print("综合颜值打分：", res7)

    # 生成全套报告
    report_paths = analyzer.save_report_all()

    # 弹出可视化窗口
    show_img = analyzer.draw_all_landmark()
    cv2.imshow("医美人脸网格分析", show_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return report_paths


if __name__ == "__main__":
    # 使用时替换为你的图片文件名
    # img_file = "aaa.jpeg"
    img_file = os.path.join("./image", "aaa.jpeg")
    run_analyse(img_file)