import numpy as np
import cv2

def horn_schunck(I1, I2, alpha=1.0, num_iter=100):
    """Compute optical flow using the Horn-Schunck method."""
    I1 = cv2.cvtColor(I1, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    I2 = cv2.cvtColor(I2, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    
    Ix = cv2.Sobel(I1, cv2.CV_32F, 1, 0, ksize=3)
    Iy = cv2.Sobel(I1, cv2.CV_32F, 0, 1, ksize=3)
    It = I2 - I1
    
    u = np.zeros_like(I1)
    v = np.zeros_like(I1)
    
    kernel = np.array([[1/12, 1/6, 1/12],
                       [1/6,  0,  1/6],
                       [1/12, 1/6, 1/12]])
    
    for _ in range(num_iter):
        u_avg = cv2.filter2D(u, -1, kernel)
        v_avg = cv2.filter2D(v, -1, kernel)
        
        numerator = (Ix * u_avg + Iy * v_avg + It)
        denominator = alpha**2 + Ix**2 + Iy**2
        d = numerator / (denominator + 1e-5)
        
        u = u_avg - Ix * d
        v = v_avg - Iy * d
    
    return u, v

def draw_optical_flow(img, u, v, step=10):
    """Draw optical flow vectors on the image."""
    h, w = img.shape[:2]
    y, x = np.mgrid[step//2:h:step, step//2:w:step]
    x = x.flatten()
    y = y.flatten()
    u = u[y, x]
    v = v[y, x]
    
    img_color = img.copy()
    for (x1, y1, dx, dy) in zip(x, y, u, v):
        x2 = int(x1 + dx * 5)
        y2 = int(y1 + dy * 5)
        cv2.arrowedLine(img_color, (x1, y1), (x2, y2), (0, 255, 0), 1, tipLength=0.3)
    
    return img_color

if __name__ == "__main__":
    cap = cv2.VideoCapture("video.mp4")
    ret, frame1 = cap.read()
    while True:
        ret, frame2 = cap.read()
        if not ret:
            break
        
        u, v = horn_schunck(frame1, frame2, alpha=1.0, num_iter=100)
        flow_img = draw_optical_flow(frame1, u, v)
        
        cv2.imshow("Optical Flow", flow_img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        
        frame1 = frame2.copy()
    
    cap.release()
    cv2.destroyAllWindows()
