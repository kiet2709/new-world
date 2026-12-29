#!/usr/bin/env bash
# Sân tập Git: tạo một repo NHÁP trong thư mục tạm, diễn lại các tình huống
# của đặc tả P1 (conflict, revert, squash, tag, reflog). Không đụng vào repo thật.
#
# Chạy trong Git Bash:   bash thu-nghiem/git-tap.sh
# Xong thì vào thư mục nó in ra ở cuối, gõ `git log --oneline --graph --all` mà xem.
set -euo pipefail

SAN=$(mktemp -d)
cd "$SAN"
git init -q -b main
git config user.name "san-tap"
git config user.email "san-tap@example.invalid"
git config core.autocrlf false   # tắt cảnh báo LF/CRLF trên Windows cho đỡ rối

buoc() { printf '\n\033[1;34m== %s\033[0m\n' "$*"; }
chay() { printf '\033[2m$ %s\033[0m\n' "$*"; eval "$@"; }

buoc "0. Commit đầu tiên"
printf 'INTERVAL=1.0\nTOPIC=tram/temp-01\n' > config.env
chay git add config.env
chay git commit -q -m "\"them config\""

buoc "1. Hai nhánh sửa CÙNG một dòng -> conflict"
chay git switch -q -c doi-interval
chay "sed -i 's/INTERVAL=1.0/INTERVAL=0.5/' config.env"
chay git commit -q -am "\"interval 0.5s\""
chay git switch -q main
chay "sed -i 's/INTERVAL=1.0/INTERVAL=2.0/' config.env"
chay git commit -q -am "\"interval 2s\""
chay "git merge doi-interval || true"
chay cat config.env
echo "-> Git không đoán được bạn muốn 0.5 hay 2.0, nên đánh dấu <<<<<<< ======= >>>>>>> để bạn tự chọn."

buoc "2. Tự giải conflict: chọn 0.5, xoá các dấu, commit"
printf 'INTERVAL=0.5\nTOPIC=tram/temp-01\n' > config.env
chay git add config.env
chay git commit -q -m "\"merge doi-interval: chon 0.5s\""

buoc "3. Revert: hoàn tác một commit bằng một commit MỚI (lịch sử không bị xoá)"
printf 'DEBUG=1\n' >> config.env
chay git commit -q -am "\"bat debug\""
chay git revert --no-edit HEAD
chay cat config.env

buoc "4. Squash: ba commit lặt vặt trên nhánh -> một commit trên main"
chay git switch -q -c them-cam-bien-2
for i in 1 2 3; do printf 'SENSOR_%s=temp-0%s\n' "$i" "$i" >> config.env; git commit -q -am "wip $i"; done
chay git log --oneline -3
chay git switch -q main
chay git merge --squash them-cam-bien-2
chay git commit -q -m "\"them 3 cam bien\""
chay git log --oneline -3

buoc "5. Tag: đánh dấu một mốc"
chay git tag -a v0.1 -m "\"P1 xong\""
chay git tag -n

buoc "6. Lỡ tay: reset --hard xoá mất commit -> cứu bằng reflog"
printf 'QUAN_TRONG=1\n' >> config.env
chay git commit -q -am "\"commit quan trong\""
chay git reset -q --hard HEAD~1
chay "git log --oneline -1   # commit quan trọng đã biến mất khỏi log"
chay "git reflog -4          # nhưng reflog vẫn nhớ"
chay "git reset -q --hard HEAD@{1}"
chay "git log --oneline -1   # đã về"

buoc "Xong. Repo nháp nằm ở:"
echo "$SAN"
echo "Xem toàn cảnh:  cd \"$SAN\" && git log --oneline --graph --all"
