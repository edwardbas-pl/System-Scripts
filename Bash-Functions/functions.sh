extract () {
    if [ ! -f "$1" ] ; then
        echo "'$1' does not exist."
        return 1
    fi

    case "$1" in
        *.tar.bz2)   tar -xvjf "$1"   ;;
        *.tar.xz)    tar -xvJf "$1"   ;;
        *.tar.gz)    tar -xvzf "$1"   ;;
        *.bz2)       bunzip2 "$1"    ;;
        *.rar)       rar x "$1"      ;;
        *.gz)        gunzip "$1"     ;;
        *.tar)       tar xvf "$1"    ;;
        *.tbz2)      tar xvjf "$1"   ;;
        *.tgz)       tar xvzf "$1"   ;;
        *.zip)       unzip "$1"      ;;
        *.Z)         uncompress "$1" ;;
        *.xz)        xz -d "$1"      ;;
        *.7z)        7z x "$1"       ;;
        *.a)         ar x "$1"       ;;
        *)           echo "Unable to extract '$1'." ;;
    esac
}

detach () {
    nohup $1 > /dev/null 2> /dev/null && notify-send "done $1"
}

2clip (){
	xclip -sel clip $1
}

B64(){
    if [[ $1 == "encode" ]];then
        APP_NAME="base64 encoder"
        MESSAGE="Mesage Encoded"

        if [[ $XDG_SESSION_TYPE == 'x11' ]]; then
            echo "X11"
            #xclip -o | base64 | xclip -selection clipboard && xclip -o | xclip -selection primary 
            xclip -o -rmlastnl | base64 | xclip -selection clipboard && xclip -o | xclip -selection primary 

            if [[ $? == 0 ]]; then
                notify-send -e -a "$APP_NAME" "$MESSAGE"
            else
                echo "Something went wrong"
            fi

        elif [[ $XDG_SESSION_TYPE == 'wayland' ]];then
            wl-paste | base64 | wl-copy 

            if [[ $? == 0 ]]; then
                notify-send -e -a "$APP_NAME" "$MESSAGE"
            else
                echo "Something went wrong"
            fi

        else
            echo "Forget About it..."
            STATUS=1
        fi


    elif [[ $1 == "decode" ]]; then
        APP_NAME="base64 decoder"
        MESSAGE="Mesage Decoded"

        if [[ $XDG_SESSION_TYPE == 'x11' ]]; then
            xclip -o -rmlastnl | base64 -d | xclip -selection clipboard && xclip -o | xclip -selection primary
            if [[ $? == 0 ]]; then
                notify-send -e -a "$APP_NAME" "$MESSAGE"
            else
                echo "Something went wrong"
            fi

        elif [[ $XDG_SESSION_TYPE == 'wayland' ]];then
            wl-paste | base64 -d | wl-copy 

            if [[ $? == 0 ]]; then
                notify-send -e -a "$APP_NAME" "$MESSAGE"
            else
                echo "Something went wrong"
            fi

        else
            echo "Forget About it..."
            STATUS=1
        fi

    fi
}
