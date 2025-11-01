import tkinter as tk
from tkinter import PhotoImage
import numpy as np
import imutils
import time
import cv2
from imutils.video import VideoStream
from threading import Thread
import pyttsx3

# One time initialization
engine = pyttsx3.init()

# Set properties _before_ you add things to say
engine.setProperty('rate', 125)    # Speed percent (can go over 100)
engine.setProperty('volume', 1)  # Volume 0-1

# load the COCO class labels our YOLO model was trained on
LABELS = open("coco.names").read().strip().split("\n")

# load our YOLO object detector trained on COCO dataset (80 classes)
print("[INFO] loading YOLO from disk...")
net = cv2.dnn.readNetFromDarknet("person.cfg", "person.weights")

# initialize a list of colors to represent each possible class label
np.random.seed(42)
COLORS = np.random.randint(0, 255, size=(len(LABELS), 3),
    dtype="uint8")

ln = net.getLayerNames()
ln = [ln[i - 1] for i in net.getUnconnectedOutLayers()]




def speak_out():
        try:
                if texts:
                    finaltext = ', '.join(texts)
                    engine.say('there is '+finaltext)
                    # Flush the say() queue and play the audio
                    engine.runAndWait()
        except:
                pass
        
def audioalert():
            t = Thread(target = speak_out,args=[])
            t.deamon = True
            t.start()


def start_detection():
    # initialize the video stream, pointer to output video file, and
    # frame dimensions
    vs = VideoStream(src=0).start()
    #vs = cv2.VideoCapture(0)
    (W, H) = (None, None)
    while True:
        # read the next frame from the file
        frame = vs.read()
        frame = imutils.resize(frame, width=500)

        # if the frame dimensions are empty, grab them
        if W is None or H is None:
            (H, W) = frame.shape[:2]
            # construct a blob from the input frame and then perform a forward
        # pass of the YOLO object detector, giving us our bounding boxes
        # and associated probabilities
        blob = cv2.dnn.blobFromImage(frame, 1 / 255.0, (224, 224),
            swapRB=True, crop=False)
        net.setInput(blob)
        start = time.time()
        layerOutputs = net.forward(ln)
        end = time.time()
     
        # initialize our lists of detected bounding boxes, confidences,
        # and class IDs, respectively
        boxes = []
        confidences = []
        classIDs = []
        centers = []
        # loop over each of the layer outputs
        for output in layerOutputs:
            # loop over each of the detections
            for detection in output:
                # extract the class ID and confidence (i.e., probability)
                # of the current object detection
                scores = detection[5:]
                classID = np.argmax(scores)
                confidence = scores[classID]
     
                # filter out weak predictions by ensuring the detected
                # probability is greater than the minimum probability
                if confidence > 0.4:
                    # scale the bounding box coordinates back relative to
                    # the size of the image, keeping in mind that YOLO
                    # actually returns the center (x, y)-coordinates of
                    # the bounding box followed by the boxes' width and
                    # height
                    box = detection[0:4] * np.array([W, H, W, H])
                    (centerX, centerY, width, height) = box.astype("int")
     
                    # use the center (x, y)-coordinates to derive the top
                    # and and left corner of the bounding box
                    x = int(centerX - (width / 2))
                    y = int(centerY - (height / 2))
     
                    # update our list of bounding box coordinates,
                    # confidences, and class IDs
                    boxes.append([x, y, int(width), int(height)])
                    confidences.append(float(confidence))
                    classIDs.append(classID)
                    centers.append((centerX, centerY))

                    # apply non-maxima suppression to suppress weak, overlapping
        # bounding boxes
        idxs = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.3)
        global texts
        texts = []

        # ensure at least one detection exists
        if len(idxs) > 0:
            # loop over the indexes we are keeping
            for i in idxs.flatten():
                # extract the bounding box coordinates
                (x, y) = (boxes[i][0], boxes[i][1])
                (w, h) = (boxes[i][2], boxes[i][3])
                # draw a bounding box rectangle and label on the frame
                color = [int(c) for c in COLORS[classIDs[i]]]
                cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                text = "{}: {:.4f}".format(LABELS[classIDs[i]],
                    confidences[i])
                cv2.putText(frame, text, (x, y - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
                #find positions of objects
                centerX, centerY = centers[i][0], centers[i][1]
                if centerX <= W/3:
                    W_pos = "left "
                elif centerX <= (W/3 * 2):
                    W_pos = "center "
                else:
                    W_pos = "right "
                            
                if centerY <= H/3:
                    H_pos = "top "
                elif centerY <= (H/3 * 2):
                    H_pos = "mid "
                else:
                    H_pos = "bottom "

                texts.append(H_pos + W_pos + LABELS[classIDs[i]])

        print(texts)
        cv2.imshow("Image", frame)
        audioalert()

            
        key = cv2.waitKey(1) & 0xFF
        # if the `q` key was pressed, break from the loop
        if key == ord("q"):
                break
     
    # release the file pointers
    print("[INFO] cleaning up...")
    vs.stop()

# Create main window
root = tk.Tk()
root.title("Object Detection and Localization for Visually Impaired People")

# Set window size and position
window_width = 600
window_height = 400
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width / 2) - (window_width / 2)
y = (screen_height / 2) - (window_height / 2)
root.geometry('%dx%d+%d+%d' % (window_width, window_height, x, y))

# Load the background image
background_image = PhotoImage(file="impaired.png")

# Create a canvas
canvas = tk.Canvas(root, width=window_width, height=window_height)
canvas.pack(fill="both", expand=True)

# Set the background image
canvas.create_image(0, 0, image=background_image, anchor="nw")

# Heading label
heading_label = tk.Label(canvas, text="OBJECT DETECTION AND LOCALIZATION FOR VISUALLY IMPAIRED PEOPLE", font=("Helvetica", 20, "bold"))
heading_label.place(relx=0.5, rely=0.1, anchor="center")

# Button
button_width = 22
button_height = 3
button_bg_color = "#4CAF50"  # Green background color
button_font_color = "white"  # White font color
button_border_color = "black"  # Black border color

start_detection_button = tk.Button(canvas, text="START DETECTION", command=start_detection, width=button_width, height=button_height, bg=button_bg_color, fg=button_font_color, highlightbackground=button_border_color)
start_detection_button.place(relx=0.5, rely=0.5, anchor="center")

# Run the Tkinter event loop
root.mainloop()
