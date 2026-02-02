#xclip -o | base64 | xclip -selection clipboard && xclip -o  xclip -selection primary && notify-send -e -a "base64-encode" "base64 encoding done" && echo ""

APP_NAME="base64 encoder"
MESSAGE="Mesage Encoded"
if [[ $XDG_SESSION_TYPE == 'x11' ]]; then
  echo "X11"
  xclip -o | base64 | xclip -selection clipboard && xclip -o  xclip -selection primary && notify-send -e -a $APP_NAME $$MESSAGE && echo ""
elif [[ $XDG_SESSION_TYPE == 'wayland' ]];then
  #echo 'Work in progress'
  wl-paste | base64 | wl-copy && notify-send -e -a $APP_NAME "$MESSAGE" && echo ""

else
  echo "Forget About it..."
fi
