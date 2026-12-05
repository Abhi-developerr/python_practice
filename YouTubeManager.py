import json

def save_video(video):
    try:
        with open("videos.txt", "w") as file:
            json.dump(video, file)
    except FileNotFoundError:
        print("Error: The file 'videos.txt' was not found.")


def load_videos():
    try:
        with open("videos.txt", "r") as file:
            videos = json.load(file)
    except FileNotFoundError:
        videos = []
    return videos

def list_videos(video):
    for index, video_name in enumerate(video, start = 1):
        print(f"{index}. {video_name['name']} - {video_name['time']}")

def add_video(video):
    name = input("Enter the name of the video: ")
    time = input("Enter the duration of the video: ")
    video.append({"name": name, "time": time})
    save_video(video)

def update_video(video):
    index = int(input("Enter the index of the video to update: "))
    list_videos(video)
    if 1 <= index <= len(video):
        name = input("Enter the new name of the video: ")
        time = input("Enter the new duration of the video: ")
        video[index - 1] = {"name": name, "time": time}
        save_video(video)
    else:
        print("Invalid index.")

def delete_video(video):
    index = int(input("Enter the index of the video to delete: "))
    list_videos(video)
    if 1 <= index <= len(video):
       del video[index - 1]
       save_video(video)
    else:
        print("Invalid index.")

def main():
    videos = load_videos()
    while True:
        print("\nYouTube Video Manager")
        print("1. List all videos")
        print("2. Add a new video")
        print("3. Update a video")
        print("4. Delete a video")
        print("5. Exit")
        
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                list_videos(videos)
            case "2":
                add_video(videos)
            case "3":
                update_video(videos)
            case "4":
                delete_video(videos)
            case "5":
                print("Exiting the program.")
                break
            case _:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()