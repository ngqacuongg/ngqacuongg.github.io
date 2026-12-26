# CLAUDE.md

Repo này là **trang cá nhân (portfolio, digital CV)** của Nguyễn Quốc Anh Cường, phục vụ qua GitHub Pages ở gốc tên miền: https://ngqacuongg.github.io/

- Repo công khai `ngqacuongg/ngqacuongg.github.io`, nhánh `main`. Mọi file push lên đều công khai.
- Trước 20/11/2026 portfolio nằm trong repo thực hành `hoc-claude-code` (thư mục `portfolio/`). Địa chỉ cũ giờ chỉ còn trang chuyển hướng về đây.
- File `.nojekyll` để Pages phục vụ file y nguyên, không chạy Jekyll.
- `gh` ở `~/.local/bin/gh`.

## Cấu trúc và ghi chú

- Một file `index.html` duy nhất. Chạy bằng `open index.html`. Khi push lên nhánh `main` sẽ lên https://ngqacuongg.github.io/
- **Giao diện "bài báo khoa học"** (chốt 05/12/2026, thay giao diện sổ tay). Người đọc chính là giáo sư hướng dẫn và hội đồng tuyển sinh; trang đọc như một bài báo:
  - Khối tiêu đề (`header.title-block`): ảnh, nhãn "Research portfolio · cập nhật …" (viên nền trắng viền mint), tên (`h1`, chữ to đậm màu mực), đơn vị công tác, khung **Tóm tắt** (`.abstract`), 3 con số (`ME.highlights` 3 phần tử đầu), link liên hệ. Ảnh và tên là thứ người xem nhìn đầu tiên.
  - Mục lục dính bên trái (`.toc`, `watchToc` tô mục đang đọc); dưới 900px thành thanh ngang dính đầu trang.
  - 8 mục đánh số (`SECTIONS`, hàm `render`): Nghiên cứu, Kinh nghiệm, Dạy học, Tự học, Lập trình, Kỹ năng, Về mình, Liên hệ. Mỗi mục có một dòng `lead`.
  - Ba thành phần dùng lại: mục đánh số (`.sec`), dòng mở rộng (`details.row`), hình có chú thích (`.fig`, "Hình n."). `numberFigs()` đánh số hình liên tục theo thứ tự xuất hiện sau mỗi lần `render`; không tự đặt số hình bằng tay.
  - Khoảng cách theo thang `--s1`…`--s8` (4–64px). Hai họ chữ: Newsreader (tên, tiêu đề, đoạn văn) và Source Sans 3 (nhãn, bảng).
  - **Bảng màu "Cá nhân - Portfolio", tỉ lệ 60/30/10** (người dùng chọn qua nhiều vòng: không tím, không rực, nền phải trung tính):
    - 60% nền trung tính: be kem `--bg #faf7f0`, trắng `--paper`; dải đầu trang mint rất nhạt `--tint #e3f2ec`.
    - 30% nội dung: chữ xám than `--ink #1f2a2e`, link/tiêu đề phụ xanh dầu `--accent #0f5e68`.
    - 10% highlight: mint trầm `--hl #2a7d72` (số mục, vạch mục lục, viền Tóm tắt), nhãn nền `--hl-bg #d4ede4`.
    - Nền tối (`data-theme="dark"`, nút "Nền tối"): xám than trung tính `#171717`, điểm nhấn mint sáng `#7fd3c9`.
    - Đổi màu thì chạy lại script tương phản (chữ thường ≥ 4,5) cho cả hai nền, mở hết `details` trước khi đo.
  - **Không dùng**: emoji, gradient, hiệu ứng chuyển động nhiều lớp, các chi tiết giấy/băng dính/giấy nhớ/hoá đơn của giao diện sổ tay cũ.
- Nội dung lấy từ CV (`~/Downloads/Cá nhân - Hồ sơ giấy tờ/NTU/NQACuong_CV.pdf`) và các artifact trên claude.ai. Toàn bộ nằm trong object `ME` ở đầu thẻ `<script>`; mỗi đoạn chữ viết dạng `["tiếng Việt", "English"]`. Thứ tự và tên mục nằm trong `SECTIONS`.
- Chương "Mình là ai" (`ME.bioLead`, `ME.story`, `ME.goal`) viết lại từ bản tự thuật `~/Downloads/Cá nhân - Hồ sơ giấy tờ/NTU/NQACuong_Autobiography_and_Research_Plan.pdf`. Không nêu tên trường hay giáo sư đang nộp hồ sơ lên trang.
- Chương "Hành trình" là các trang nhật ký xếp dọc (`ME.journey`, hàm `journeyRows`): học vấn, thực tập (BV Bệnh Nhiệt đới, ĐH Y Dược, Touching Soul Center 07–10/2026 với vai trò Undergraduate Psychology Intern; người dùng muốn mốc này đứng **trước** mốc RA BV Bệnh Nhiệt đới), Cuộc thi Sáng tạo Tế bào gốc 2025, và hai mốc trợ lý nghiên cứu đang làm song song: BV Bệnh Nhiệt đới (từ 06/2026, ngay sau thực tập ở ĐH Y Dược) và BV Quân y 175 (từ 08/2026). Mốc có `now: true` mở sẵn. **3 poster về vi khuẩn kháng carbapenem thuộc mốc RA BV Bệnh Nhiệt đới**, không phải đợt thực tập vi sinh 2025. Hoạt động ngoại khoá nằm ở `ME.alongside`.
  - Bấm một mốc mở ra sản phẩm của mốc đó (`items`): poster (`{ p: "poster", i }` trỏ vào `ME.posters`), brochure Dinh dưỡng (`{ p: "brochure" }`, mở sách lật), hoặc chứng nhận (`{ p: "cert", … }`). Người dùng muốn poster và dự án nằm trong timeline, nên chương Nghiên cứu không còn lưới "Dự án & poster" riêng.
  - Ảnh chứng nhận là `img/cert-<năm>-<nơi cấp>-<nội dung>.jpg` (ảnh lớn + `-sm`), dựng từ PDF bằng PDFKit. **Chứng nhận ĐH Y Dược đã che dòng ngày sinh**; chứng nhận mới phải soát ngày sinh, số giấy tờ tuỳ thân trước khi đưa lên.
  - Giải ở Cuộc thi Tế bào gốc: **Giải Khuyến khích – Top 18 thuộc đội TEISC (poster CAR-T)**, người dùng đã xác nhận. Poster hiPSC là poster cá nhân, không có giải. Tổng cộng 2 giải poster (thêm giải Bình chọn nhiều nhất).
- Chương "Nghiên cứu": 4 câu hỏi (`ME.interests`) và các nghiên cứu đang tham gia (`ME.studies`). Dữ liệu `ME.nutrition` và `ME.posters` dùng cho các hình trong timeline (hàm `itemFigure` → `figure`).
  - Brochure Dinh dưỡng mở cửa sổ sách lật (`openBook`, `bookHTML`, `flipBook`): hai ảnh mặt giấy được cắt bằng CSS thành 8 trang theo `ME.nutrition.pages`; lật quá trang cuối thì hiện cả hai mặt. Ảnh xuất từ Canva của người dùng; **không dán link `canva.link` lên trang vì đó là link chỉnh sửa**.
  - Poster CHRO và hiPSC lấy từ ảnh người dùng dán vào chat (1414 × 2000), vì Canva không cho xuất thiết kế của tài khoản khác.
- Chương "Dạy & chia sẻ" là tài liệu gia sư Sinh học lớp 10 cho một học sinh trường International German School (`ME.tutor`, hàm `tutorHTML`). Nguồn ở `~/Downloads/[TS]/Crystal - IGS/`; **không đưa tên học sinh lên trang** (tên thư mục và phiếu gốc có tên học sinh).
  - **Tổng hợp theo kì** (người dùng yêu cầu 29/11): `ME.tutor.terms` là danh sách kì; mỗi kì có `units` gộp các stage K thành chặng theo mạch dạy của trường. Kì 1 lớp 10 = 13 K, 4 chặng: K1–K4, K5–K7, K8–K10, K11–K13 (trùng cách chia slides/video/cheat sheet). Mỗi chặng là một thẻ gọn (`Chặng N · Kx–Ky · <tên>`, nút `data-unit`); bấm thì mở `.upanel` ngay bên dưới với từng K một dòng (`kRow`): visual tương tác, slides, video, cheat sheet Anh–Việt/Anh–Đức và 3 phiếu bài tập. Chỉ một chặng mở một lúc (`grid-auto-flow: dense` để bảng chi tiết nằm ngay sau hàng thẻ). Sang kì mới: thêm một phần tử vào `terms`, sửa `next`. Tài liệu dùng chung nhiều stage ghi `ks: [từ, đến]`. Stage K có 3 phiếu: K1 = AB1–3 … K13 = AB37–39 (dòng "Topic block N" trong phiếu xác nhận điều này).
  - Visual tương tác của mỗi chặng là `files/visual-genetics-k1-k4.html` và `visual-genetics-k5-k13.html` trong thư viện riêng (link "← Portfolio" trỏ về địa chỉ tuyệt đối), là bản sao của hai artifact bài học trên claude.ai (Genetics Stage 1, Stage 2), mở thẳng phần `#kN`. Khi người dùng sửa artifact, đọc lại artifact rồi chép lại; bản sao đã được thêm link "← Portfolio", đoạn đồng bộ sáng/tối theo `portfolio-theme`, `scroll-margin-top` và đoạn cuộn tới `#kN` sau khi tải. **Bỏ khối "Kế hoạch … trước bài kiểm tra" có ngày cụ thể** (lịch riêng của học sinh) ở bản công khai.
  - 39 phiếu bài tập là bản người dùng dịch từ phiếu tiếng Đức của giáo viên, nên **chỉ hiện tên, không cho tải** (người dùng đã chọn vậy).
  - Slides, cheat sheet và video nằm trong `files/` của thư viện riêng: slides là PDF xuất từ .pptx bằng PowerPoint, cheat sheet là PDF xuất từ .docx bằng Word (cả hai qua `osascript`, nên đặt `with timeout of 300 seconds` vì app khởi động chậm). Mỗi bộ K1–K4, K5–K7, K8–K10, K11–K13 có một slides, hai cheat sheet (Anh–Việt, Anh–Đức) và một video `video-genetics-kX-kY.mp4` kèm ảnh bìa `-cover.jpg`. Video mở trong cửa sổ `#vidDlg`.
- **Thư viện riêng** (người dùng yêu cầu 24/12): mọi tài liệu ở Dạy học và Tự học (slides, cheat sheet, video, trang visual, phiếu bài tập, link artifact claude.ai) **không được nằm dạng gốc trong repo**. Người xem chỉ thấy tên mục kèm dấu khoá và dòng "email cho mình nếu cần xem"; chủ nhập mật khẩu (nút "Thư viện riêng" ở chân trang) thì thấy đủ link như thư viện.
  - Bản gốc ở `~/Downloads/Cá nhân - Portfolio - Thư viện riêng/`: `files/` (pdf, mp4, ảnh bìa, html visual) và `links.json` ánh xạ `"@khoá"` → `{"u": link}` | `{"f": "files/x.pdf"}` | `{"f": "files/x.mp4", "p": "files/x-cover.jpg"}` | `{"list": [...]}` (39 tên phiếu bài tập ở `@worksheets-bio`).
  - Trong `index.html` các trường `url`, `src`, `lesson`, `practice`, `video`, `slides`, `worksheets` chỉ ghi `"@khoá"` (khoá = `@` + 10 ký tự đầu SHA-256 của link/đường dẫn gốc, hoặc tên tự đặt). Hàm `lk(khoá, nhãn)` vẽ link khi đã mở khoá, ngược lại vẽ `<span class="locked">`.
  - Thêm tài liệu mới: chép file vào `files/`, thêm khoá vào `links.json`, ghi khoá vào `index.html`, rồi chạy `python3 -I tools/library.py build`. Lệnh build **từ chối chạy nếu index.html còn link `claude.ai/artifact` hay đường dẫn `media/`, `lessons/`**, và báo khoá thiếu. Kết quả là `library/m.bin` (danh mục mã hoá), `library/<id>.bin`, `library/salt.json`; build lại cùng nội dung ra cùng byte.
  - Mật khẩu do người dùng tự đặt bằng `python3 tools/library.py init` trong Terminal (Claude không biết mật khẩu); khoá dẫn xuất lưu ở `~/.config/ngqacuongg-library/key.json`, ngoài repo. Đổi mật khẩu: `init --force` rồi `build`. Trình duyệt lưu khoá ở `localStorage` `portfolio-lib` sau lần mở đầu; nút "Khoá thư viện" xoá nó.
  - Mật mã: PBKDF2-SHA256 600k vòng → AES-256-CTR + HMAC-SHA256 (WebCrypto ở trang, `openssl` + thư viện chuẩn ở script).
  - `media/` và `lessons/` đã được xoá khỏi lịch sử git (24/12). Đừng thêm lại.
  - Mỗi chặng Sinh học (`units[].sum`) và mỗi module ESS (`modules[].sum`) có một câu tóm tắt công khai ở đầu bảng chi tiết.
- Mục Liên hệ và CV chỉ dùng email công việc `cuong.nguyen.220214@alumni.fulbright.edu.vn` (`ME.emails`). **Không đưa email cá nhân lên**, người dùng đã yêu cầu bỏ.
- CV rút gọn công khai: chỉ có trang `cv/index.html` để xem. **Người dùng không cho tải CV**: không có file PDF trên trang, không có nút tải. Nếu cần xuất PDF để gửi riêng, dùng `cv/html2pdf.swift` và giữ file ngoài repo.
- Ngoại lệ duy nhất về thư viện ngoài: font Newsreader từ Google Fonts (đủ dấu tiếng Việt). Font hệ thống kiểu Iowan/Georgia hiện sai dấu chữ ư, ơ.
- Trang công khai: không đưa số điện thoại, GPA hay liên hệ người tham chiếu trong CV lên nếu người dùng chưa đồng ý. Link artifact claude.ai mặc định là riêng tư, người xem chỉ mở được khi người dùng đã bật chia sẻ.
- Chương "Học code" (`ME.school`, `ME.build`) gọi GitHub API công khai lúc mở trang (`loadGitHub`) để lấy thời gian push của từng repo và 6 commit mới nhất của repo này, nên push xong là trang tự mới. Kết quả lưu tạm 30 phút ở khoá `portfolio-gh` vì API giới hạn 60 lần/giờ cho mỗi người xem. Repo môn học hay dự án mới thì thêm tay vào `ME.school` / `ME.build`.
- `localStorage`: khoá `portfolio-theme` (`light` hoặc `dark`, mặc định sáng; hai trang visual cũng đọc khoá này), `portfolio-lib` (khoá thư viện riêng), `portfolio-lang` (vi/en) và `portfolio-gh` (bộ đệm GitHub).

## Bảo mật (từ 24/12/2026)

- `index.html` và `cv/index.html` có thẻ `Content-Security-Policy`. Trang chính chỉ được tải từ chính nó, Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) và gọi `api.github.com`; CV không chạy script. Thêm font, ảnh, script hay API từ nơi khác thì phải thêm host đó vào CSP, nếu không trình duyệt sẽ chặn. Kiểm tra bằng console (lỗi "Refused to load…").
- File trong thư viện riêng mở bằng Blob URL nên chịu cùng CSP với trang (trang bài học HTML vẫn chạy script nội tuyến và font Google).
- Nhánh `main` có ruleset `protect-main`: cấm xoá nhánh và cấm force push. Lần nào cần viết lại lịch sử (như xoá file khỏi lịch sử) thì tạm tắt ruleset trên GitHub, làm xong bật lại.
- Wiki và Projects đã tắt; Actions chỉ cho action của GitHub, token workflow chỉ đọc.

## Cách làm việc với người dùng

- Trả lời bằng **tiếng Việt**. Code, tên file và commit message có thể dùng tiếng Anh.
- Người dùng đang học, nên khi làm việc hãy giải thích ngắn gọn *vì sao* chọn cách làm đó, không chỉ đưa kết quả.
- Trước khi đưa tài liệu mới lên (chứng nhận, poster, video), soát thông tin riêng tư: ngày sinh, số điện thoại, tên học sinh, lịch học có ngày cụ thể.

## Quy ước đặt tên (người dùng rất coi trọng, phải giữ nhất quán)

- **File**: `<loại>-<năm hoặc chủ đề>-<nội dung>[-<biến thể>][-sm].<đuôi>`, chữ thường, gạch nối, không dấu. Loại đứng đầu để file cùng loại nằm cạnh nhau.
  - `img/poster-2026-ecoli-chro.jpg`, `img/cert-2025-ump-molbio.jpg`, `img/prizeboard-2025-stemcell.jpg`, `img/brochure-2026-nutrition-cover.jpg`
  - Thư viện riêng: `files/slides-genetics-k1-k4.pdf`, `files/cheatsheet-genetics-k1-k4-en-vi.pdf`, `files/video-genetics-k1-k4.mp4` + `-cover.jpg`, `files/visual-genetics-k1-k4.html`
  - Ảnh thu nhỏ luôn là `-sm`. Đổi tên thì dùng `git mv` và sửa mọi tham chiếu (cả trang chuyển hướng trong repo `hoc-claude-code/portfolio/`).
- **Tên hiển thị**: `<Loại> <phạm vi> · <nội dung>`, cùng một từ cho cùng một loại ở mọi chỗ.
  - Dạy học: `Slides K1–K4`, `Cheat sheet K1–K4 · Anh–Việt`, `Video K1–K4 · <tựa>`, `Visual K1 · <công cụ>`.
  - Chứng nhận: `Chứng nhận · <nội dung>` / `Certificate · <nội dung>`; bảng giải: `Bảng giải · …` / `Prize board · …`.
  - Tự học (`ME.learn`): mỗi bài là `{ n, title, lesson, practice, video }` (`lesson`/`practice` là một link, hoặc cặp `[link tiếng Việt, link tiếng Anh]` khi bài có hai bản; hàm `link2` chọn theo ngôn ngữ đang xem), hiện `Bài N · <tên> · bài giảng · thực hành · video`. Trường nào thiếu thì bỏ qua (ví dụ tuần ôn chỉ có `practice`); `draft` (link bản nháp, hiện là "bản nháp") dùng cho bài có thêm một Doc như mini-review tuần 33 của dự án trục ruột–não. Chủ đề nhiều bài (như Công nghệ sữa, 32 bài) thêm `parts: [{ from, to, title }]` để gom thành các mục thu gọn `Phần A · <tên> · Bài 1–8`. **Không chèn ảnh cắt từ slides/video vào trang** (người dùng yêu cầu 29/11); danh sách bài chỉ là chữ. Mỗi chủ đề có một **hình minh hoạ cơ chế phẳng, có nhãn** mô tả đúng nội dung dự án (người dùng chê tranh trừu tượng là "đơn giản hoá", 05/12): `art: "img/illus-selfstudy-<chủ đề>.svg"`, vẽ bằng `python3 -I tools/illus-selfstudy.py img` (mỗi chủ đề một hàm). Ở danh sách hiện hình thu nhỏ 200px; mở chủ đề thì hiện hình lớn kèm chú thích "Hình n.", bấm để phóng to. Chủ đề mới thì thêm một hàm vẽ cùng kiểu (nhãn tiếng Anh, màu theo bảng màu trên, không emoji, không ảnh AI). Ảnh `video-…-cover.jpg` vẫn giữ làm ảnh chờ của trình phát video (cắt ở 30% độ dài; nếu rơi vào khung trống thì cắt lại ở mốc khác).
  - **Mỗi bài tự học có đủ ba phần: slides bài giảng (`lesson`), trang thực hành (`practice`) và video cơ chế (`video`). Khi thêm bài, phải tìm video, đừng bỏ sót.** Video thường là file mp4 trong trang thực hành (`Artifact list scope:"files"`), có khi nhúng base64 ngay trong `index.html` của trang thực hành, hoặc nằm trong kho asset của deck (`scope:"assets"`, slide `video`). Chép về `files/video-<chủ đề>-l<n>.mp4` của thư viện riêng (chủ đề: `masld`, `network`, `dairy`, `wine`; `gutbrain` để dành cho dự án tự học trục ruột–não riêng của người dùng) kèm ảnh bìa `-cover.jpg` (lấy khung hình bằng AVFoundation). Video có khi chỉ nằm trong chat của project claude.ai (không có trong artifact): khi đó nhờ người dùng tải mp4 về Downloads rồi chép vào. Deck dạng Slides (như Công nghệ sữa L1–L32) kèm sẵn ảnh bìa jpg trong kho asset, dùng luôn làm `-cover.jpg`.
  - **Lesson thì gọi lesson hết, practice thì practice hết**, không trộn "quiz", "bài tập", "lab"…

## Nguyên tắc trình bày

- **Tinh giản từng trang** (người dùng yêu cầu 29/11): lúc đầu chỉ hiện tiêu đề/thẻ gọn, chi tiết phải bấm mới mở, từng tầng một (ví dụ Dạy học: chặng → danh sách K → tài liệu của K; Tự học: hình nhỏ → hình lớn và danh sách bài). Đoạn giới thiệu chỉ một dòng.
