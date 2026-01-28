#!/bin/python

import os


def sort_file(filename):
    DOCUMENT_DIR_NAME = "Documents"
    VIDEO_DIR_NAME = "Videos"
    PICTURES_DIR_NAME = "Pictures"
    DISK_IMAGE_DIR_NAME = "ISO"
    ARCHIVE_DIR_NAME = "Archives"
    AUDIO_DIR_NAME = "Audio"
    WINDOWS_DIR_NAME = "Windows_Programs"
    BOOKS_DIR_NAME = "Books"
    DOCUMENT_FILE_TYPES = [".pdf", ".doc", ".docx", ".odf", ".xslsx", ".csv",".pptx",".ppsx",".ppt",".pps",".ods"]
    VIDEO_FILE_TYPES = [".mp4", ".mkv", ".gif",'.webm','.rmvb','.avi','.m4v']
    PICTURE_FILE_TYPES = [".jpg", ".jpeg", ".png", ".webp",".heic",'.heif']
    DISK_IMAGE_FILE_TYPES = [".iso", ".img", ".dmg"]
    AUDIO_FILE_TYPES = ['.ogg','.wav','.mp3','.flac','.m4a']
    ARCHIVE_FILE_TYPES = [".7z", ".zip", ".rar", ".tar", ".tar.gz", ".tar.xz"]
    WINDOWS_EXE = ['.exe',".appimage"]
    DDD_FILES = [".stl"]
    BOOKS_FILES = ['.epub','.mobi']


    if os.path.splitext(filename)[1].lower() in DOCUMENT_FILE_TYPES:
        if not os.path.exists(DOCUMENT_DIR_NAME):
            os.mkdir(DOCUMENT_DIR_NAME)
            os.replace(filename, "./"+DOCUMENT_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+DOCUMENT_DIR_NAME+"/"+filename)
            pass
        pass

    if os.path.splitext(filename)[1].lower() in VIDEO_FILE_TYPES:
        if not os.path.exists(VIDEO_DIR_NAME):
            os.mkdir(VIDEO_DIR_NAME)
            os.rename(filename, "./"+VIDEO_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+VIDEO_DIR_NAME+"/"+filename)
            pass
        pass

    if os.path.splitext(filename)[1].lower() in PICTURE_FILE_TYPES:
        if not os.path.exists(PICTURES_DIR_NAME):
            os.mkdir(PICTURES_DIR_NAME)
            os.replace(filename, "./"+PICTURES_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+PICTURES_DIR_NAME+"/"+filename)
            pass
        pass

    if os.path.splitext(filename)[1].lower() in DISK_IMAGE_FILE_TYPES:
        if not os.path.exists(DISK_IMAGE_DIR_NAME):
            os.mkdir(DISK_IMAGE_DIR_NAME)
            os.replace(filename, "./"+DISK_IMAGE_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+DISK_IMAGE_DIR_NAME+"/"+filename)
            pass
        pass

    if os.path.splitext(filename)[1].lower() in ARCHIVE_FILE_TYPES:
        if not os.path.exists(ARCHIVE_DIR_NAME):
            os.mkdir(ARCHIVE_DIR_NAME)
            os.replace(filename, "./"+ARCHIVE_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+ARCHIVE_DIR_NAME+"/"+filename)
            pass
        pass

    if os.path.splitext(filename)[1].lower() in AUDIO_FILE_TYPES:
        if not os.path.exists(AUDIO_DIR_NAME):
            os.mkdir(AUDIO_DIR_NAME)
            os.replace(filename, "./"+AUDIO_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+AUDIO_DIR_NAME+"/"+filename)
            pass
        pass

    if os.path.splitext(filename)[1].lower() in WINDOWS_EXE:
        if not os.path.exists(WINDOWS_DIR_NAME):
            os.mkdir(WINDOWS_DIR_NAME)
            os.replace(filename, "./"+WINDOWS_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+WINDOWS_DIR_NAME+"/"+filename)
            pass
        pass

    if os.path.splitext(filename)[1].lower() in BOOKS_FILES:
        if not os.path.exists(BOOKS_DIR_NAME):
            os.mkdir(BOOKS_DIR_NAME)
            os.replace(filename, "./"+BOOKS_DIR_NAME+"/"+filename)
            pass
        else:
            os.replace(filename, "./"+BOOKS_DIR_NAME+"/"+filename)
            pass
        pass


def main():
    pwd = os.getcwd()
    ls = os.listdir(pwd)
    for i in ls:
        if not os.path.isdir(i):
            sort_file(i)
    # print("Hello World")
    # for root, dirs, files in os.walk('.', topdown=False):
    #     for i in files:
    #         print(i)
    #         print(os.path.join(root, name))
    return 0


if __name__ == "__main__":
    main()
