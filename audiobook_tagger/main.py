import natsort
import json
import os


def get_metadata(file_name:str) -> dict:
    if os.path.exists(file_name):
        with open(file_name, 'r') as file:
            data = json.load(file)
            return data
    else:
        return None
    return 0


def filter_list(ls,file_format) -> list:
    out_list = []
    for i in ls:
        if os.path.splitext(i)[-1] == file_format:
            out_list.append(i)
    return out_list


def main():
    pwd = os.getcwd()
    ls = os.listdir(pwd)
    ls = natsort.natsorted(ls)
    lista = filter_list(ls,".m4b")
    lista_len = len(lista)
    metadata_file = ("metadata.json")

    if os.path.exists(metadata_file):
        metadata = get_metadata(metadata_file)
        print(metadata)
    else:
        print("No "+metadata_file+" file found. Exiting...")
        return 1

    book_title = metadata.get("title") or "Unknown"
    book_author = metadata.get("author") or "Unknown"
    book_release_year = metadata.get("release_year") or "Unknown"
    book_series = metadata.get("series") or "Unknown"
    book_order_in_series = metadata.get("order_in_series") or "Unknown"

    for i in range(1,lista_len+1):
        command = ""
        part_number = str(i)+"/"+str(lista_len)
        #partr = str(i)+"/"+str(lista_len)
        if book_order_in_series != "Unknown" and book_series != "Unknown":
            command += " --rDNSatom  "+str(book_order_in_series)+" name=mvin domain=com.apple.itunes "
            #input(book_order_in_series)
        if book_series != "Unknown":
            command += " --TVShowName '" + book_series + "'"
        if book_title != "Unknown":
            command += " --title '" + book_title + "'"
        if book_author != "Unkown":
            command += " --artist '" + book_author + "'"
        if book_title != "Unknown":
            command += " --album '" + book_title + "'"

        if os.path.exists("./cover.jpg"):
            command += " --artwork 'cover.jpg'"
        if command != '':
            os.system("atomicparsley '" + lista[i-1] + "' --metaEnema --overWrite")
            command = "atomicparsley '" + lista[i-1] +"' "+ command + " --genre 'Audiobook' --tracknum '" + part_number + "' --overWrite"
            print(command)
            os.system(command)

        new_filename = ''
        if book_author != "Unknown":
            new_filename += book_author
        if book_author != "Unknown" and book_title != "Unknown":
            new_filename += " "
        if book_title != "Unknown":
            new_filename += book_title
        if new_filename != '':
            new_filename += ' '
            new_filename += str(i)
            new_filename = new_filename.replace(" ","_")+".m4b"
            move_command = "mv '" + lista[i-1] + "' '" + new_filename+"'"
            if lista[i-1] != new_filename:
                os.system(move_command)
            else:
                pass
    return 0

if __name__ =="__main__":
    main()
