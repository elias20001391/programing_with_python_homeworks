








import time
import os
import json
import ctypes
import msvcrt
from pathlib import Path



json_file_save_every_thing = str(Path(__file__).resolve().parent / "data.json")



def save_data(data):
    global json_file_save_every_thing
    temp_file = json_file_save_every_thing + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    os.replace(temp_file, json_file_save_every_thing)

def load_data():
    global json_file_save_every_thing
    if not os.path.exists(json_file_save_every_thing):
        return {}
    try:
        with open(json_file_save_every_thing, "r", encoding="utf-8") as file:
            data = json.load(file)
            return {int(k): v for k, v in data.items()}
    except json.JSONDecodeError:
        print("data file have problem")
        return {}

def show_dict(play_list:dict) -> None:
    song_is_print = 0
    print("your play list is :")
    for i in list(play_list):
        print(f"{i} : {play_list[i]}")
        song_is_print += 1
    if song_is_print <= 0 :
        print(play_list.items())

def fix_function(play_list:dict) -> dict:
    values = list(play_list.values())
    dict_jadid = dict.fromkeys(range(1, len(play_list) + 1))
    for i, value in enumerate(values, start=1):
        dict_jadid[i] = value
    show_dict(dict_jadid)
    return dict_jadid

def find_function(play_list:dict) -> None:
    find_with_what = input("find with 1.song number  2.song name  3.album name  4.song singer  5.sabk  6.path : ").casefold().strip()
    match find_with_what:
        case "1" | "song number":
            while True:
                number_of_song = input("enter song number : ").casefold().strip()
                if number_of_song.isdigit():
                    number_of_song = int(number_of_song)
                    break
                else:
                    print("you shoud enter number")
            if number_of_song in play_list:
                print(f"{number_of_song} : {play_list[number_of_song]}")
            else:
                print("this song doesnt exit")
        case "2" | "song name":
            song_name_person_want = input("enter song name : ").casefold().strip()
            song_found = 0
            for i in play_list:
                if play_list[i]["song name"] == song_name_person_want:
                    print(f"song you want is {i} : {play_list[i]}")
                    song_found += 1
            if song_found == 0:
                print("this song doesnt exit")
        case "3" | "album name":
            song_name_album_person_want = input("enter song album name : ").casefold().strip()
            song_found = 0
            for i in play_list:
                if play_list[i]["album name"] == song_name_album_person_want:
                    print(f"song you want is {i} : {play_list[i]}")
                    song_found += 1
            if song_found == 0:
                print("this song doesnt exit")
        case "4" | "song singer":
            song_singer_person_want = input("enter song singer : ").casefold().strip()
            song_found = 0
            for i in play_list:
                if play_list[i]["singer"] == song_singer_person_want:
                    print(f"song you want is {i} : {play_list[i]}")
                    song_found += 1
            if song_found == 0:
                print("this song doesnt exit")
        case "5" | "sabk":
            sabk_mad_nazar = ""
            while True:
                song_singer_person_want = input("1.pop  2.rock  3.sonati  4.rap : ").casefold().strip()
                match song_singer_person_want:
                    case "1" | "pop":
                        sabk_mad_nazar = "pop"
                        break
                    case "2" | "rock":
                        sabk_mad_nazar = "rock"
                        break
                    case "3" | "sonati":
                        sabk_mad_nazar = "sonati"
                        break
                    case "4" | "rap":
                        sabk_mad_nazar = "rap"
                        break
                    case _:
                        print("invalid sabk")
            song_found = 0
            for i in play_list:
                if play_list[i]["sabk"] == sabk_mad_nazar:
                    print(f"song you want is {i} : {play_list[i]}")
                    song_found += 1
            if song_found == 0:
                print("this song doesnt exit")
        case "6" | "path":
            song_path_person_want = input("enter song path : ").strip()
            song_found = 0
            for i in play_list:
                if play_list[i]["path"] == song_path_person_want:
                    print(f"song you want is {i} : {play_list[i]}")
                    song_found += 1
            if song_found == 0:
                print("this song doesnt exit")
        case _:
            print("invalid")

def remove_song(play_list:dict) -> dict:
    dict_jadid = play_list.copy()
    type_remove = input("remove with  1.song number  2.song name  3.album name  4.song sabk  5.song singer  6.path : ").casefold().strip()
    match type_remove:
        case "1" | "song number":
            while True:
                number_of_song = input("enter number of song : ").casefold().strip()
                if number_of_song.isdigit():
                    number_of_song = int(number_of_song)
                    break
                else :
                    print("you shoud enter number")
            if number_of_song in dict_jadid:
                value_deleted = dict_jadid.pop(number_of_song)
                print(f"you delete {number_of_song} : {value_deleted}")
                dict_jadid = fix_function(dict_jadid)
            else:
                print("this song doesnt exit")
        case "2" | "song name" :
            number_song_found = 0
            name_of_song_person_want_remove = input("enter name of song : ").casefold().strip()
            for i in list(dict_jadid):
                if dict_jadid[i]["song name"] == name_of_song_person_want_remove:
                    values_remove = dict_jadid.pop(i)
                    print(f"you remove {i} : {values_remove}")
                    number_song_found += 1
            if number_song_found == 0:
                print("in your play list you dont have song with this name")
            else :
                dict_jadid = fix_function(dict_jadid)
        case "3" | "album name" :
            number_song_found = 0
            album_name_of_song_person_want_remove = input("enter name of song : ").casefold().strip()
            for i in list(dict_jadid):
                if dict_jadid[i]["album name"] == album_name_of_song_person_want_remove:
                    values_remove = dict_jadid.pop(i)
                    print(f"you remove {i} : {values_remove}")
                    number_song_found += 1
            if number_song_found == 0:
                print("in your play list you dont have song with this album name")
            else :
                dict_jadid = fix_function(dict_jadid)
        case "4" | "song sabk" :
            number_song_found = 0
            sabki_ke_baiad_hazf_beshe = ""
            while True:
                sabk_of_song_person_want_remove = input("1.pop  2.rap  3.sonati  4.rock : ").casefold().strip()
                match sabk_of_song_person_want_remove:
                    case "1" | "pop":
                        sabki_ke_baiad_hazf_beshe = "pop"
                        break
                    case "2" | "rap":
                        sabki_ke_baiad_hazf_beshe = "rap"
                        break
                    case "3" | "sonati":
                        sabki_ke_baiad_hazf_beshe = "sonati"
                        break
                    case "4" | "rock":
                        sabki_ke_baiad_hazf_beshe = "rock"
                        break
                    case _:
                        print("this sabk invalid")
            for i in list(dict_jadid):
                if dict_jadid[i]["sabk"] == sabki_ke_baiad_hazf_beshe:
                    values_remove = dict_jadid.pop(i)
                    print(f"you remove {i} : {values_remove}")
                    number_song_found += 1
            if number_song_found == 0:
                print("in your play list you dont have song with this sabk")
            else :
                dict_jadid = fix_function(dict_jadid)
        case "5" | "song singer" :
            number_song_found = 0
            singer_of_song_person_want_remove = input("enter name of singer : ").casefold().strip()
            for i in list(dict_jadid):
                if dict_jadid[i]["singer"] == singer_of_song_person_want_remove:
                    values_remove = dict_jadid.pop(i)
                    print(f"you remove {i} : {values_remove}")
                    number_song_found += 1
            if number_song_found == 0:
                print("in your play list you dont have song with this singer")
            else :
                dict_jadid = fix_function(dict_jadid)
        case "6" | "path":
            number_song_found = 0
            path_of_song_person_want_remove = input("enter name of song : ").strip()
            for i in list(dict_jadid):
                if dict_jadid[i]["path"] == path_of_song_person_want_remove:
                    values_remove = dict_jadid.pop(i)
                    print(f"you remove {i} : {values_remove}")
                    number_song_found += 1
            if number_song_found == 0:
                print("in your play list you dont have song with this name")
            else :
                dict_jadid = fix_function(dict_jadid)
        case _:
            print("this type invalid")
    return dict_jadid

def edit_function(play_list:dict) -> dict:
    play_list_jadid = play_list.copy()
    song_number_shoud_change = ""
    print()
    while True:
        song_you_want_edit = input("enter song number you want edit : ").casefold().strip()
        if song_you_want_edit.isdigit() :
            song_number_shoud_change = int(song_you_want_edit)
            break
        else:
            print("invalid")
    print()
    if song_number_shoud_change in play_list_jadid:
        what_person_want_edit = input("edit 1.song number  2.song name  3.song singer  4.album name  5.sabk  6.path : ").casefold().strip()
        print()
        match what_person_want_edit:
            case "1" | "song number":
                new_number = ""
                while True:
                    new_number_of_song = input("enter new number : ").casefold().strip()
                    if new_number_of_song.isdigit() :
                        new_number = int(new_number_of_song)
                        break
                    else:
                        print("you shoud enter number")

                if new_number < 1:
                    new_number = 1
                if new_number > len(play_list_jadid):
                    new_number = len(play_list_jadid)
                values = list(play_list_jadid.values())
                special_values = values.pop(song_number_shoud_change - 1)
                values.insert(new_number - 1, special_values)
                play_list_jadid = {
                    i: value for i, value in enumerate(values, start=1)
                }
                show_dict(play_list_jadid)
            case "2" | "song name":
                new_song_name = input("enter new song : ").casefold().strip()
                item_jadid = play_list_jadid[song_number_shoud_change].copy()
                item_jadid["song name"] = new_song_name
                for i in play_list_jadid:
                    if i != song_number_shoud_change and play_list_jadid[i] == item_jadid:
                        print("also you had this song")
                        break
                else:
                    play_list_jadid[song_number_shoud_change] = item_jadid
                    play_list_jadid = fix_function(play_list_jadid)
            case "3" | "song singer":
                new_singer = input("enter new singer : ").casefold().strip()
                item_jadid = play_list_jadid[song_number_shoud_change].copy()
                item_jadid["singer"] = new_singer
                for i in play_list_jadid:
                    if i != song_number_shoud_change and play_list_jadid[i] == item_jadid:
                        print("also you had this song")
                        break
                else:
                    play_list_jadid[song_number_shoud_change] = item_jadid
                    play_list_jadid = fix_function(play_list_jadid)
            case "4" | "album name":
                new_album_name = input("enter new album name : ").casefold().strip()
                item_jadid = play_list_jadid[song_number_shoud_change].copy()
                item_jadid["album name"] = new_album_name
                for i in play_list_jadid:
                    if i != song_number_shoud_change and play_list_jadid[i] == item_jadid:
                        print("also you had this song")
                        break
                else:
                    play_list_jadid[song_number_shoud_change] = item_jadid
                    play_list_jadid = fix_function(play_list_jadid)
            case "5" | "sabk":
                new_sabk = ""
                while True:
                    new_sabk_input = input("1.pop  2.rap  3.sonati  4.rock : ").casefold().strip()
                    match new_sabk_input:
                        case "1" | "pop":
                            new_sabk = "pop"
                            break
                        case "2" | "rap":
                            new_sabk = "rap"
                            break
                        case "3" | "sonati":
                            new_sabk = "sonati"
                            break
                        case "4" | "rock":
                            new_sabk = "rock"
                            break
                        case _:
                            print("invalid")

                item_jadid = play_list_jadid[song_number_shoud_change].copy()
                item_jadid["sabk"] = new_sabk
                for i in play_list_jadid:
                    if i != song_number_shoud_change and play_list_jadid[i] == item_jadid:
                        print("also you had this song")
                        break
                else:
                    play_list_jadid[song_number_shoud_change] = item_jadid
                    play_list_jadid = fix_function(play_list_jadid)
            case "6" | "path":
                new_song_path = ""
                while True:
                    new_song_path_vorodi = input("enter new path: ").strip()
                    if os.path.isfile(new_song_path_vorodi) and (new_song_path_vorodi.endswith(".mp3") or new_song_path_vorodi.endswith(".Mp3") or new_song_path_vorodi.endswith(".MP3")):
                        new_song_path = new_song_path_vorodi
                        break
                    else :
                        print("invalid")
                item_jadid = play_list_jadid[song_number_shoud_change].copy()
                item_jadid["path"] = new_song_path
                for i in play_list_jadid:
                    if i != song_number_shoud_change and play_list_jadid[i] == item_jadid:
                        print("also you had this song")
                        break
                else:
                    play_list_jadid[song_number_shoud_change] = item_jadid
                    play_list_jadid = fix_function(play_list_jadid)
            case _:
                print("invalid")
    else :
        print("this song doesnt exit")
    return play_list_jadid

def add_song(play_list:dict) -> dict:
    dict_jadid = play_list.copy()
    song_number = len(dict_jadid) + 1
    song_name = input("enter song name : ").casefold().strip()
    album_name = input("enter song album name : ").casefold().strip()
    singer = input("enter song singer : ").casefold().strip()
    sabk_song = ""
    path = ""
    while True:
        path_vorodi = input("enter path song: ").strip()
        if os.path.isfile(path_vorodi) and (path_vorodi.endswith(".mp3") or path_vorodi.endswith(".Mp3") or path_vorodi.endswith(".MP3")):
            path = path_vorodi
            break
        else:
            print("this is invalid")
    while True:
        sabk_song_input = input("1.pop  2.rock  3.sonati  4.rap : ").casefold().strip()
        match sabk_song_input:
            case "1" | "pop" :
                sabk_song = "pop"
                break
            case "2" | "rock" :
                sabk_song = "rock"
                break
            case "3" | "sonati" :
                sabk_song = "sonati"
                break
            case "4" | "rap" :
                sabk_song = "rap"
                break
            case _:
                print("tis sabk invalid")
    item_movaghat = {song_number:{"song name":song_name,"sabk":sabk_song,"album name":album_name,"singer":singer,"path":path}}
    for i in play_list:
        if play_list[i] == item_movaghat[song_number]:
            print("also you have this song")
            break
    else :
        dict_jadid.update(item_movaghat)
        print(f"you add {song_number} : {item_movaghat[song_number]}")
        dict_jadid = fix_function(dict_jadid)
    return dict_jadid

def play_function(play_list: dict) -> None:
    if os.name != "nt":
        print("this player works only on windows.")
        input("press enter to continue...")
        return

    if not play_list:
        print("your playlist is empty.")
        input("press enter to continue...")
        return

    try:
        songs = sorted(play_list.items(), key=lambda item: int(item[0]))
    except (TypeError, ValueError):
        print("your playlist has invalid song numbers.")
        input("press enter to continue...")
        return

    while True:
        number_text = input("enter song number you want to play: ").strip()
        if number_text.isdigit():
            requested_number = int(number_text)
            break
        print("You should enter a number.")

    selected_index = next(
        (i for i, (number, _) in enumerate(songs)
         if int(number) == requested_number),
        None
    )

    if selected_index is None:
        print("this song doesn't exist.")
        input("press enter to continue...")
        return


    winmm = ctypes.WinDLL("winmm")
    mci_send = winmm.mciSendStringW
    mci_send.argtypes = [
        ctypes.c_wchar_p, ctypes.c_wchar_p,
        ctypes.c_uint, ctypes.c_void_p
    ]
    mci_send.restype = ctypes.c_uint

    mci_error = winmm.mciGetErrorStringW
    mci_error.argtypes = [
        ctypes.c_uint, ctypes.c_wchar_p, ctypes.c_uint
    ]
    mci_error.restype = ctypes.c_int

    alias = "python_music_player"

    def send_command(command):
        error_code = mci_send(command, None, 0, None)
        if error_code:
            message = ctypes.create_unicode_buffer(256)
            mci_error(error_code, message, 256)
            raise RuntimeError(message.value or f"MCI error {error_code}")

    def query_status(item):
        result = ctypes.create_unicode_buffer(100)
        error_code = mci_send(
            f"status {alias} {item}", result, 100, None
        )
        if error_code:
            return ""
        return result.value

    current_index = selected_index
    volume = 20
    paused = False
    finished = False
    running = True
    opened = False

    def stop_and_close():
        nonlocal opened
        if opened:
            try:
                send_command(f"stop {alias}")
            finally:
                send_command(f"close {alias}")
                opened = False

    def start_song(index):
        nonlocal current_index, paused, finished, opened

        current_index = index % len(songs)
        song_number, info = songs[current_index]
        path = str(info.get("path", "")).strip()

        if not path or not os.path.isfile(path):
            raise FileNotFoundError(f"Song file not found: {path}")

        if '"' in path:
            raise ValueError('The file path contains an unsupported quote character.')

        stop_and_close()
        send_command(f'open "{path}" type mpegvideo alias {alias}')
        opened = True
        send_command(f"set {alias} time format milliseconds")
        send_command(f"setaudio {alias} volume to {volume * 10}")
        send_command(f"play {alias}")
        paused = False
        finished = False

    try:
        start_song(current_index)

        while running:
            while msvcrt.kbhit():
                key = msvcrt.getwch().lower()

                if key in ("\x00", "\xe0"):
                    if msvcrt.kbhit():
                        msvcrt.getwch()
                    continue

                if key == "q":
                    running = False
                    break

                elif key == "n":
                    start_song(current_index + 1)

                elif key == "f":
                    start_song(current_index - 1)

                elif key == "u":
                    volume = min(100, volume + 5)
                    if opened:
                        send_command(f"setaudio {alias} volume to {volume * 10}")

                elif key == "d":
                    volume = max(0, volume - 5)
                    if opened:
                        send_command(f"setaudio {alias} volume to {volume * 10}")

                elif key == "p":
                    if not opened:
                        continue
                    if paused:
                        send_command(f"resume {alias}")
                        paused = False
                        finished = False
                    elif finished:
                        send_command(f"play {alias}")
                        paused = False
                        finished = False
                    else:
                        send_command(f"pause {alias}")
                        paused = True

            if not running:
                break

            if opened and not paused and not finished:
                mode = query_status("mode")
                if mode == "stopped":
                    try:
                        position = int(query_status("position") or 0)
                        length = int(query_status("length") or 0)
                        if length > 0 and position >= length:
                            finished = True
                    except ValueError:
                        pass

            os.system("cls")
            song_number, info = songs[current_index]

            print("=" * 62)
            print("                         NOW PLAYING")
            print("=" * 62)
            print(f"Song Number : {song_number}")
            print(f"Song Name   : {info.get('song name', 'Unknown')}")
            print(f"Singer      : {info.get('singer', 'Unknown')}")
            print(f"Album       : {info.get('album name', 'Unknown')}")
            print(f"Path        : {info.get('path', '')}")
            print("-" * 62)
            print(f"Volume      : {volume}%")

            if paused:
                print("Status      : Paused")
            elif finished:
                print("Status      : Finished - press P to replay")
            else:
                print("Status      : Playing")

            print("-" * 62)
            print("F: Previous   N: Next   U: Volume +5%   D: Volume -5%")
            print("P: Play/Pause                 Q: Quiet (Back to Menu)")
            time.sleep(0.05)

    except (RuntimeError, FileNotFoundError, ValueError) as error:
        print(f"Playback error: {error}")
        input("Press Enter to return to the main menu...")

    finally:
        try:
            stop_and_close()
        except RuntimeError:
            pass

    print("returned to main menu.")
    time.sleep(1)




play_dict = load_data()
time_work = 0




def main():
    global play_dict
    global time_work
    while True:
        time_work += 1
        if time_work > 5:
            time_work = 0
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
        print()
        menu_asli = input("1.add  2.remove  3.show  4.edit  5.find  6.play  7.exit : ").casefold().strip()
        print()
        match menu_asli:
            case "1" | "add":
                play_dict = add_song(play_dict)
                save_data(play_dict)
            case "2" | "remove" :
                play_dict = remove_song(play_dict)
                save_data(play_dict)
            case "3" | "show":
                show_dict(play_dict)
            case "4" | "edit" :
                play_dict = edit_function(play_dict)
                save_data(play_dict)
            case "5" | "find" :
                find_function(play_dict)
            case "6" | "play":
                play_function(play_dict)
            case "7" |  "exit":
                print("goodbye")
                break
            case _:
                print("invalid")




main()