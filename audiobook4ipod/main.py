from mutagen.mp3 import MP3
from mutagen.mp4 import MP4
import os
from natsort import natsorted
import json

def filter_list(ls,file_format) -> list:
    out_list = []
    for i in ls:
        if os.path.splitext(i)[-1] == file_format:
            out_list.append(i)
    return out_list

def create_chapter_list(chapters) -> list:
    suma = 0
    audiobook = []
    audiobook_chapter = []
    # print(chapters)
    for i in chapters:
        print(i)
        audio = MP4(i)
        length = round(audio.info.length/60,2)
        # input(length)
        suma = suma + length
        print(suma)
        if suma >= 600:
            audiobook_chapter.append(i)
            audiobook.append(audiobook_chapter)
            print("zeruje")
            suma = 0
            audiobook_chapter = []
            pass
        else:
            audiobook_chapter.append(i)
    if suma < 600:
        audiobook.append(audiobook_chapter)
    return audiobook

def concat_chapter(lista:list,chapter_name:int,book_name:str):
    if os.path.exists("./out"):
        pass
    else:
        os.system("mkdir -p ./out")
        # os.chdir("./out")
    string ="concat:"
    for i in lista:
        if os.path.splitext(i)[1] == '.m4b':
            command = 'ffmpeg -i "'+i+'" -c copy "'+str(os.path.splitext(i)[0])+'.ts"'
            os.system(command)
            if lista.index(i) == 0:# or ls.index(i) == len(ls)-1:
                pass
            else:
                string = string+"|"
            string = string+ str(os.path.splitext(i)[0]+".ts")
    command = 'ffmpeg -i "'+string+'" -c aac "./out/'+ str(chapter_name) +'.m4b"'
    # input(command)
    os.system(command)
    # input(command)
    # command = 'ffmpeg -i "./out/' + str(chapter_name) + '.mp3" -c:v copy  -c:a libfdk_aac -b:a 44100 "./out/' + str(chapter_name) + '.m4b"'
    # os.system(command)
    # os.system("rm './out/"+str(chapter_name)+".mp3'")
    return 0

def get_book_title(pwd) -> str:
    return os.path.basename(pwd)

def get_book_author(pwd) -> str:
    os.chdir(pwd)
    os.chdir("../")
    name = os.path.basename(os.getcwd())
    os.chdir(pwd)
    return name

def get_metadata(file_name:str) -> dict:
    if os.path.exists(file_name):
        with open(file_name, 'r') as file:
            data = json.load(file)
            return data
    else:
        return None

    # print(json.dumps(data, indent=4))
    return 0

def main() -> int:
    pwd = os.getcwd()
    ls = os.listdir(pwd)
    ls = natsorted(ls)
    lista = filter_list(ls,".m4b")
    audiobook = create_chapter_list(lista)
    book_title = get_book_title(pwd)
    book_author = get_book_author(pwd)
    metadata_file = ("metadata.json")
    if os.path.exists(metadata_file):
        metadata = get_metadata(metadata_file)
        print(metadata)
    else:
        print("No "+metadata_file+" file found. Exiting...")
        return 1

    try:
        if metadata["author"] == "":
            book_author = "Unknown"
        else:
            book_author = metadata["author"]

        if metadata["title"] == "":
            book_title = "Unknown"
        elif metadata["title"] != "":
            book_title = metadata["title"]
        else:
            book_title = "Unknown"
        # metadata = get_metadata("sample.json")
    except KeyError as key:
        key_string = str(key).replace("'", "")
        if key_string == 'title':
            book_title = "Unknown"
        if key_string == "author":
            book_author = "Unknown"

    # input(audiobook)
    for i in audiobook:
        numer = audiobook.index(i)+1
        concat_chapter(i,numer,os.path.basename(pwd))
        # command = 'atomicparsley "./out/'+str(numer)+'.m4b"   --stik "Audiobook" --artist "'+book_author+'"  --album "'+book_title+'" --genre "Audiobook"  --tracknum '+str(numer)+'/'+str(len(audiobook))+' --artwork "cover.jpg" --overWrite'
        if os.path.exists("./cover.jpg"):
            command = 'atomicparsley "./out/'+str(numer)+'.m4b"   --stik "Audiobook"   --title "'+book_title+' '+ str(numer)+'/'+str(len(audiobook))+'"   --artist "'+book_author+'"  --album "'+book_title+'" --genre "Audiobook"  --tracknum '+str(numer)+'/'+str(len(audiobook))+' --artwork "cover.jpg" --overWrite'
        else:
            command = 'atomicparsley "./out/'+str(numer)+'.m4b"   --stik "Audiobook"   --title "'+book_title+' '+ str(numer)+'/'+str(len(audiobook))+'"   --artist "'+book_author+'"  --album "'+book_title+'" --genre "Audiobook"  --tracknum '+str(numer)+'/'+str(len(audiobook))+'  --overWrite'
        os.system(command)
    os.system("rm *.ts")
    return 0

if __name__ == "__main__":
    main()
