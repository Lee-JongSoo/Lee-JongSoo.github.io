# Lee-JongSoo.github.io

[study-notes](https://github.com/Lee-JongSoo/study-notes) 공부노트를 [Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy) 테마로 보여 주는 블로그입니다.

- 주소: <https://lee-jongsoo.github.io>

## 글이 올라가는 흐름

```text
study-notes 에 push
  └─ notify-blog.yml : repository_dispatch(study-notes-updated) 전송
       └─ 이 저장소 pages-deploy.yml
            1. study-notes 를 _notes_src/ 로 체크아웃
            2. tools/sync_notes.py : posts.yml 에 있는 노트 → _posts/, 그림 → assets/img/posts/<slug>/
            3. Jekyll 빌드 + html-proofer 검사
            4. GitHub Pages 배포
```

`_posts/*.md` 와 `assets/img/posts/` 는 빌드할 때마다 만들어지므로 커밋하지 않습니다. 글은 study-notes 에서만 고칩니다.

## 처음 한 번 해야 하는 설정

1. 이 저장소 **Settings → Pages → Source** 를 **GitHub Actions** 로 둡니다.
2. GitHub 에서 fine-grained personal access token 을 만듭니다. 대상 저장소는 `Lee-JongSoo.github.io` 하나, 권한은 **Contents: Read and write** 만 줍니다.
3. study-notes 저장소 **Settings → Secrets and variables → Actions** 에 `BLOG_DISPATCH_TOKEN` 이라는 이름으로 그 토큰을 넣습니다.

토큰이 없어도 이 저장소의 Actions 탭에서 **Build and Deploy → Run workflow** 로 직접 배포할 수 있고, 매일 한 번 자동으로도 다시 빌드합니다.

## 로컬에서 보기

Ruby 3.x 가 필요합니다.

```bash
git clone https://github.com/Lee-JongSoo/study-notes.git _notes_src
pip install pyyaml && python3 tools/sync_notes.py _notes_src .
bundle install && bundle exec jekyll s
```

## License

테마 스타터는 [MIT](LICENSE) 라이선스입니다.
