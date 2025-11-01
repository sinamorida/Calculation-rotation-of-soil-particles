import cv2
import numpy as np
import matplotlib.pyplot as plt

def find_contours(image):
    # تبدیل تصویر به خاکستری
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    _, thresholded = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY )
    
    # if np.mean(thresholded) > 100:
    #     thresholded = cv2.bitwise_not(thresholded)
    
    # عملیات مورفولوژیکی برای حذف نویزهای کوچک
    # kernel = np.ones((5, 5), np.uint8)
    # opening = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel, iterations=2)
    
    # پیدا کردن کانتورها
    gray = cv2.Canny(thresholded,20,200)
    contours, _ = cv2.findContours(gray, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    return contours

def calculate_angle(contour):
    # داده‌های کانتور را به فرمت مناسب تبدیل کنید
    data = contour.reshape((contour.shape[0], 2)).astype(np.float64)
    
    # انجام تحلیل مؤلفه‌های اصلی (PCA)
    mean, eigenvectors = cv2.PCACompute(data, mean=None)
    
    # محاسبه زاویه اصلی
    angle = np.arctan2(eigenvectors[0, 1], eigenvectors[0, 0])
    angle = np.degrees(angle)
    return angle

def process_image(image_path):
    # خواندن تصویر
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Unable to open image.")
        return
    
    # پیدا کردن کانتورها
    contours = find_contours(image)
    angles = []
    
    for contour in contours:
        try:
            # فیلتر کردن کانتورها بر اساس مساحت
            area = cv2.contourArea(contour)
            if area < 50:  # حداقل مساحت برای یک ذره معتبر
                continue
            
            # محاسبه زاویه
            angle = calculate_angle(contour)
            angles.append(angle)
            print(f'Angle: {angle} degrees')
            
            # رسم کانتور و محور اصلی
            cv2.drawContours(image, [contour], -1, (0, 255, 0), 2)
            rows, cols = image.shape[:2]
            [vx, vy, x, y] = cv2.fitLine(contour, cv2.DIST_L2, 0, 0.01, 0.01)
            x, y, vx, vy = x.flatten()[0], y.flatten()[0], vx.flatten()[0], vy.flatten()[0]  # Extract scalar values
            lefty = int((-x * vy / vx) + y)
            righty = int(((cols - x) * vy / vx) + y)
            cv2.line(image, (cols - 1, righty), (0, lefty), (0, 0, 255), 2)
        except Exception as e:
            print(f"Error processing contour: {e}")
            continue
    
    # نمایش تصویر با کانتورها و زاویه‌ها
    cv2.imshow('Image with contours and angles', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # تعداد کل ذرات
    num_particles = len(angles)
    print(f"Total number of particles: {num_particles}")
    
    # رسم هیستوگرام زاویه‌ها
    plt.hist(angles, bins=30, edgecolor='black')
    plt.xlabel('Angle (degrees)')
    plt.ylabel('Frequency')
    plt.title('Histogram of Particle Angles')
    
    # ذخیره نمودار به عنوان فایل تصویری
    histogram_image_path = 'particle_angle_histogram.png'
    plt.savefig(histogram_image_path)
    
    # نمایش تصویر ذخیره شده
    histogram_image = cv2.imread(histogram_image_path)
    cv2.imshow('Histogram of Particle Angles', histogram_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# مسیر تصویر را وارد کنید
image_path = r"C:\Users\Sina\Desktop\prj\riahi\5000.tif"
process_image(image_path)
