from pymongo import MongoClient
from bson import ObjectId

connection_string = "mongodb://localhost:27017/"
client = MongoClient(connection_string)

db = client["youtube"]

def add_video(name, time):
    video = {"name": name, "time": time}
    db.videos.insert_one(video)
    print("Video added successfully.")

def list_videos():
    videos = db.videos.find()
    for video in videos:
        print(f"ID: {video['_id']}, Name: {video['name']}, Time: {video['time']}")

def update_video(video_id, name, time):
   result = db.videos.update_one({"_id": ObjectId(video_id)}, {"$set": {"name": name, "time": time}})
    print("Video updated successfully.")

    if result.matched_count == 0:
        print("No video found with the given ID.")
    else:
        print("Video updated successfully.")

def delete_video(video_id):
   result = db.videos.delete_one({"_id": ObjectId(video_id)})
    print("Video deleted successfully.")
    if result.deleted_count == 0:
        print("No video found with the given ID.")
    else:
        print("Video deleted successfully.")

def main():
    while True:
        print("youTube Manager with PyMongo")
        print("1. Add Video")
        print("2. List Videos")
        print("3. Update Video")
        print("4. Delete Video")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter video name: ")
            time = input("Enter video time: ")
            add_video(name, time)
        elif choice == '2':
            list_videos()
        elif choice == '3':
            video_id = input("Enter video ID to update: ")
            name = input("Enter new video name: ")
            time = input("Enter new video time: ")
            update_video(video_id, name, time)
        elif choice == '4':
            video_id = input("Enter video ID to delete: ")
            delete_video(video_id)
        elif choice == '5':
            break


if __name__ == "__main__":
    main()
