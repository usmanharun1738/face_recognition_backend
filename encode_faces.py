import face_recognition
import os
import pickle

EMPLOYEE_DIR = "employees"
ENCODING_FILE = "encodings.pkl"

known_encodings = []
known_names =[]


print(" Starting face encoding process...\n")

for filename in os.listdir(EMPLOYEE_DIR):
    if filename.lower().endswith((".jpg",".jpeg",".png")):
        path =os.path.join(EMPLOYEE_DIR, filename)
        name=os.path.splitext(filename)[0]

        print(f" Processing {name}...")

        try:
            image = face_recognition.load_image_file(path)
            encodings =face_recognition.face_encodings(image, model='small')


            if len(encodings)>0:
                known_encodings.append(encodings[0])
                known_names.append(name)
                print(f"Face encoded for {name}")
            else:
                print(f"NO face found in{filename}, skipping...")

        except Exception as e:
            print(f" Error processing {filename}: {e}")

print(f"\n Encoding complete: {len(known_encodings)} faces encoded")

if len(known_encodings)>0:
    with open(ENCODING_FILE, "wb") as f:
        pickle.dump({"encodings": known_encodings, "names": known_names}, f)
    print(f" ENcoding saved to {ENCODING_FILE}")
else:
    print(f"No encoding generated, Please check your images.")
