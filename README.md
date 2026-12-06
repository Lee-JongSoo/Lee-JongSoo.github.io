# Lee-JongSoo.github.io

백엔드 개발에서 직접 겪은 장애와 문제 해결 경험을 기록하는 블로그입니다. [Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy) 테마를 씁니다.

- 주소: <https://lee-jongsoo.github.io>

## 글 쓰는 흐름

1. 초안은 `_drafts/<slug>.md` 에 씁니다. 이 폴더는 `.gitignore` 에 들어 있어 커밋되지 않고, 블로그에도 나가지 않습니다.
2. 그림은 `assets/img/posts/<slug>/` 에 넣고 본문에서 `/assets/img/posts/<slug>/fig-01.png` 로 겁니다.
3. 완성되면 `_posts/YYYY-MM-DD-<slug>.md` 로 옮기고 front matter 의 `date` 를 맞춘 뒤 커밋·푸시합니다.
4. `main` 에 푸시하면 GitHub Actions 가 빌드·링크 검사 후 GitHub Pages 에 배포합니다. Actions 탭의 **Build and Deploy → Run workflow** 로 직접 배포할 수도 있습니다.

글에는 회사명, 내부 서비스명, 내부 API·도메인을 쓰지 않습니다.

## 로컬에서 보기

Ruby 3.x 가 필요합니다. `--drafts` 를 붙이면 초안도 함께 보입니다.

```bash
bundle install && bundle exec jekyll s --drafts
```

## License

테마 스타터는 [MIT](LICENSE) 라이선스입니다.
