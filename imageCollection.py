import cv2
import os
import time
import uuid

IMAGES_PATH = 'Tensorflow/workspace/images/collectedImages'

labels = ['hello', 'thanks', 'yes', 'no', 'iloveyou']
number_imgs = 15

for label in labels:
    path = os.path.join(IMAGES_PATH, label)
    os.makedirs(path, exist_ok=True)

    cap = cv2.VideoCapture(0)
    print('Collection images for {}'.format(label))
    time.sleep(5)

    for imgnum in range(number_imgs):
        ret, frame = cap.read()
        imgname = os.path.join(IMAGES_PATH, label, label+'.'+'{}.jpg'.format(str(uuid.uuid4())))
        if ret and frame is not None:
            cv2.imwrite(imgname, frame)
        else:
            print(f"Failed to capture image fo r{label}, skipping...")
            continue
            
        cv2.imshow('frame', frame)
        time.sleep(2)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()



