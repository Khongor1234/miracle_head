# Miracle Head — 話し合うAIカウンセリング / AI counseling that talks it through

<p align="center"><sub>AI感情カウンセリング · AI emotional counseling</sub></p>

**[日本語](#日本語) | [English](#english) | [Technical reference](#technical-reference)**

<p align="center">
  <img src="assets/story-1280.gif" alt="Why I made it: a friend who easily feels low said ChatGPT's answers did not reach their heart, so I built an AI where five emotions talk it through / 友だちが「ChatGPTは心に響かない」と言ったので、5つの感情が話し合うAIを作った" width="70%">
</p>

<p align="center">
  <img src="assets/characters.gif" alt="The five emotion characters, animated: Sadness, Anger, Joy, Fear, Disgust (カナシミ・イカリ・ヨロコビ・ビビリ・ムカムカ)" width="100%">
</p>

> **Try it / 試す:** https://miracle-head.vercel.app/ — a prototype; please do not enter personal or confidential information. 試作のため、個人情報や機密情報は入力しないでください。
>
> This is a supportive role-play prototype, **not** a medical or clinical tool. 支援的なロールプレイの試作であり、医療・臨床用のツールではありません。

---

## 日本語

### なぜ作ったか

きっかけは、身近な友だちでした。気持ちが落ち込みやすく、毎日気にかけていた友だちが、「ChatGPTの返事は、心に響かない」と言ったのです。

いまのChatGPTのようなAIは、何を相談しても**いつも「ひとつの色」**で答えます。でも、人の気持ちは一色ではありません。うれしい自分、怖がる自分、怒っている自分が、同時にいます。

「相談するなら、1人のAIより**たくさんのエージェント**がいたほうがいいのでは？」——この考えから生まれたのが Miracle Head です。映画『インサイド・ヘッド』のように、5つの感情にそれぞれ1人のエージェントを割り当て、話し合って1つの答えを出してもらいます。

### どんなアプリ？

悩みを書くと、**5つの感情キャラクター**（ヨロコビ・カナシミ・イカリ・ビビリ・ムカムカ）が一緒に考え、**チームで選んだ1つの返答**を返してくれる相談AIです。1人のAIの意見ではなく、5つの視点を通した答えが届きます。

<img src="assets/screenshot-reply.jpg" alt="返答画面: 右側に5つの感情が議論し採点する様子" width="100%">

画面の右側の「Thinking Process」では、返答がどう選ばれたかを見られます。

### 返答ができるまで（3ステップ）

```mermaid
flowchart LR
    A["あなたのメッセージ"] --> B["① 下書き<br>5つの感情が<br>それぞれ返答案を書く"]
    B --> C["② 相互採点<br>他の案を読んで修正し、<br>お互いに点数をつける"]
    C --> D["③ 1つの返答<br>いちばん信頼された案を<br>あなたに返す"]
```

1. **下書き** — 5つの感情が、それぞれの立場で返答案を書きます。
2. **相互採点** — 互いの案を読んで直し、他の4人の案に点数をつけます（全部で20件の評価）。
3. **1つの返答** — 点数が最も高かった案を、あなたへの返答として表示します。「Why this reply?」から、選ばれた理由と点数を確認できます。

### 安全面

「死にたい」「自殺」「消えたい」などの言葉が含まれると、危機対応用のプロンプトに切り替わります。返答は、まず気持ちを受け止め、今すぐ危険がないかを尋ね、緊急窓口・地域の相談窓口・信頼できる人への連絡をすすめるように指示されています。

### 実験：カウンセリングとして役に立つか（2026年6月）

最終発表（2026年6月）で行った実験です。

- **評価の方法** — カウンセリングの対話ログを評価する LLM（電気通信大学 稲葉研究室の [KokoroChat](https://github.com/UEC-InabaLab/KokoroChat) 用モデル）を使いました。KokoroChat は日本最大規模のカウンセリング対話データ（6,589件）で、20項目を0〜5点で評価し、合計（100点満点）を最終評価とします。
- **予備実験** — 実際の対話ログ1,000件をランダムに選んで評価しました。相談者本人の評価は平均 63.13、評価用LLMは平均 67.15で、**評価用LLMのほうが高めに出る傾向**がありました。また、評価用LLMの点は60点前後と100点付近に偏って集まっていました。
- **結果** — Miracle Head で17件の対話（1件あたり約10往復）を実行した評価の平均は **50.12** でした。評価の高い対話もありましたが、元の対話ログの平均を下回るものが多く、**人間のカウンセラーの対話には届いていません**。
- **使ったモデル** — Gemma 4 31B IT（4bit、`mlx-community/gemma-4-31b-it-4bit`）、GPU は NVIDIA RTX A6000。公開デモは Gemini を使っています。

<p align="center">
  <img src="assets/experiment-preliminary.jpg" alt="予備実験：クライアントの評価（左、平均63.13）と評価用LLMの評価（右、平均67.15）のヒストグラム" width="80%"><br>
  <sub>予備実験（1,000件）：左は相談者本人の評価（平均 63.13）、右は評価用LLMの評価（平均 67.15）。最終発表の資料より。</sub>
</p>

<p align="center">
  <img src="assets/experiment-result.jpg" alt="Miracle Head の17対話の評価用LLMスコアのヒストグラム、平均50.12" width="60%"><br>
  <sub>Miracle Head の17対話の評価（平均 50.12）。最終発表の資料より。</sub>
</p>

数字では届かなかった一方、使ってみて分かったことがあります。

- 自分の気持ちに近い感情のエージェントの返答が、選ばれやすい。
- 自分では思いつかない提案が出ることがある。
- 人と違って感情的に話せるので、本音を出しやすい。
- 感情ごとに「共感が多い」「提案が多い」などの傾向の違いがある。感情が偏ったときは、ほかの感情を出させようとする。

なお、ラウンド数を2にしたのは、議論として最低限必要で、3回以上だと回答までの時間が長すぎるためです。また、感情の数は、心理学の基本6感情のうち、驚きを感情でなく反応とする見方があるため、5つにしています。

**これからの課題：** 実際のユーザーに使ってもらった評価、感情ごとのコメント履歴を見られるようにした効果の調査、長い対話、ほかのモデルでの比較。

### 使われている技術

FastAPI（バックエンド）· React + Vite（フロントエンド）· Gemini API（またはローカルのOpenAI互換API）· Supabase（会話の保存）· Vercel（公開）。日本語と英語を画面右上で切り替えられます。

起動方法は下の [Technical reference](#technical-reference) を見てください。

---

## English

### Why I made it

It started with a friend. They easily feel low, and I worried about them every day. They told me: “ChatGPT’s answers don’t reach my heart.”

Today's chatbots, ChatGPT included, tend to answer in **one colour**: the same single voice whatever you bring. But a person's feelings are not one colour. Part of you is happy, part afraid, part angry, all at once.

So I asked: for counseling, wouldn't **several agents** be better than one? That idea became Miracle Head. Like in *Inside Out*, each of five emotions gets its own agent, and they talk it through to one answer.

### What is it?

You write what is on your mind, and **five emotion characters** — Joy, Sadness, Anger, Fear and Disgust — think it through together and give you **one reply the whole team chose**. Instead of one AI's opinion, you get an answer shaped by five points of view.

<img src="assets/screenshot-reply.jpg" alt="Reply screen: the five emotions discussing and scoring on the right" width="100%">

The "Thinking Process" panel on the right shows how the reply was chosen.

### How a reply is made (3 steps)

```mermaid
flowchart LR
    A["Your message"] --> B["1. Drafts<br>Each of the five emotions<br>writes a reply"]
    B --> C["2. Peer scores<br>They read, revise and<br>score each other's replies"]
    C --> D["3. One reply<br>The reply the team trusts<br>most comes to you"]
```

1. **Drafts** — each emotion writes a reply from its own point of view.
2. **Peer scores** — they read and revise each other's drafts, then each scores the other four (20 reviews in total).
3. **One reply** — the highest-scoring draft is shown as the answer. "Why this reply?" shows the scores behind the choice.

### Safety

Messages containing crisis wording such as `死にたい`, `自殺` or `消えたい` switch to a safety prompt. The reply is instructed to acknowledge the person's feelings, ask whether they are in immediate danger, and encourage contacting emergency or local crisis support, or a trusted person.

### Experiment: is it useful as counseling? (June 2026)

This is the experiment from my final presentation (June 2026).

- **How it was scored** — with an LLM that rates counseling dialogue logs (a model built on [KokoroChat](https://github.com/UEC-InabaLab/KokoroChat) at the Inaba Lab, The University of Electro-Communications). KokoroChat is the largest Japanese counseling-dialogue dataset (6,589 dialogues); 20 items are rated 0–5 and the total (out of 100) is the final score.
- **Preliminary check** — I scored 1,000 randomly chosen real dialogues. The clients' own ratings averaged 63.13 and the scoring LLM averaged 67.15, so **the scoring LLM tends to be more generous**. Its scores were also skewed, clustering around 60 and near 100.
- **Result** — 17 Miracle Head dialogues (about 10 turns each) averaged **50.12**. Some scored high, but many fell below the average of the original logs, so **it did not reach the level of human counselors' dialogues**.
- **Model used** — Gemma 4 31B IT (4-bit, `mlx-community/gemma-4-31b-it-4bit`) on an NVIDIA RTX A6000. The public demo uses Gemini.

<p align="center">
  <img src="assets/experiment-preliminary.jpg" alt="Preliminary check: histograms of client ratings (left, mean 63.13) and scoring-LLM ratings (right, mean 67.15)" width="80%"><br>
  <sub>Preliminary check (1,000 dialogues): client ratings on the left (mean 63.13), scoring-LLM ratings on the right (mean 67.15). From the final presentation slides.</sub>
</p>

<p align="center">
  <img src="assets/experiment-result.jpg" alt="Histogram of scoring-LLM scores for the 17 Miracle Head dialogues, mean 50.12" width="60%"><br>
  <sub>Scores of the 17 Miracle Head dialogues (mean 50.12). From the final presentation slides.</sub>
</p>

The score fell short, but using it taught me some things:

- The reply from the emotion closest to my own feeling tended to be chosen.
- It sometimes offered suggestions I would not have thought of.
- Unlike with a person, I could speak emotionally and let my real feelings out.
- Each emotion has its own tendency (more empathy, more suggestions). When the mix leaned to one emotion, the system tried to bring out another.

Why two rounds: a debate needs at least two, and more than two makes the reply too slow. Why five emotions: they follow the basic emotions from psychology; surprise is sometimes seen as a reaction rather than an emotion, which leaves five.

**Next:** evaluation with real users, the effect of showing each emotion's comment history, longer dialogues, and other models.

### Built with

FastAPI (backend) · React + Vite (frontend) · Gemini API, or a local OpenAI-compatible API · Supabase (storing conversations) · Vercel (hosting). The 日本語 / EN switch is at the top right of the app.

To run it yourself, see the [Technical reference](#technical-reference) below.

---

## Technical reference

### Quick start

```bash
cp .env.example .env     # then put your own GEMINI_API_KEY in .env
uv sync
cd frontend && npm install && cd ..
make start               # backend :8001, frontend :5173
```

Open `http://localhost:5173`. Stop with `make stop` (it kills processes named `backend.main` and `vite`, so close other Vite servers first).

### LLM Configuration

Create a `.env` file in the project root:

```env
DEFAULT_LLM_MODEL=gemini-2.5-flash-lite
GEMINI_API_KEY=your_google_ai_studio_api_key_here
LOCAL_LLM_URL=http://localhost:8000
LOCAL_LLM_MODEL=kokoro-chat
DATA_DIR=data/conversations
DIALOGUE_DIR=data/dialogues
```

The frontend model field controls which backend is used. Model names starting with `gemini` or `models/gemini` are sent to the Gemini API. Other model names are sent to the local OpenAI-compatible endpoint at `${LOCAL_LLM_URL}/v1/chat/completions`.

The frontend never asks for or stores API keys.

### Linux Server Storage

For persistent JSON storage on a Linux server, point the backend at server-owned directories:

```env
DATA_DIR=/var/lib/llm-debate/conversations
DIALOGUE_DIR=/var/lib/llm-debate/dialogues
```

Create the folders and give the backend user write access:

```bash
sudo mkdir -p /var/lib/llm-debate/conversations /var/lib/llm-debate/dialogues
sudo chown -R $USER:$USER /var/lib/llm-debate
```

The full app session JSON is saved to `DATA_DIR`. The simplified dataset-style JSON is saved to `DIALOGUE_DIR` with numeric filenames such as `1.json`, `2.json`, and `3.json`:

```json
{
  "dialogue": [
    {
      "role": "client",
      "time": "2026-05-27T18:00:00",
      "utterance": "こんにちは"
    },
    {
      "role": "counselor",
      "time": "2026-05-27T18:00:05",
      "utterance": "こんにちは。相談員です。"
    }
  ]
}
```

Example backend command:

```bash
uv run uvicorn backend.main:app --host 0.0.0.0 --port 8001
```

### Configuration

`config.json`:

```json
{
  "default_llm_model": "gemini-2.5-flash-lite"
}
```

### Deploy to Vercel + Supabase

The frontend and the backend are two Vercel projects from this one repository.
Vercel functions have no persistent disk, so the backend stores conversations in Supabase
whenever `SUPABASE_URL` and `SUPABASE_SECRET_KEY` are set (local runs keep using JSON files).

1. **Supabase**: create a project, open the SQL editor, and run
   `supabase/migrations/20261030000000_conversations.sql`.
   Copy the project URL and a **secret** key (`sb_secret_...`) from Project Settings → API Keys.
2. **Backend project** on Vercel: import this repo with Root Directory = repository root.
   Vercel picks up FastAPI from `[tool.vercel] entrypoint` in `pyproject.toml`; `vercel.json`
   allows a 300 s run for the five-agent round. Environment variables:

   | Name | Value |
   |------|-------|
   | `GEMINI_API_KEY` | Google AI Studio key |
   | `APP_PASSWORD` | the shared password users type into the app |
   | `PUBLIC_ACCESS` | `true` instead of `APP_PASSWORD` for an open demo (cap the Gemini spend first) |
   | `SUPABASE_URL` | `https://<project>.supabase.co` |
   | `SUPABASE_SECRET_KEY` | the `sb_secret_...` key |
   | `CORS_ORIGINS` | `https://miracle-head.vercel.app` (comma-separated if several) |
   | `ELEVENLABS_API_KEY` | optional, for TTS |

   On Vercel the API refuses to run without `APP_PASSWORD` or `PUBLIC_ACCESS=true` (503) and without Supabase settings.
3. **Frontend project** (Root Directory = `frontend`): set `VITE_API_URL` to the backend URL and redeploy.

Only Gemini models work in the cloud; local OpenAI-compatible models need `LOCAL_LLM_URL` to be reachable from Vercel.

Export the dataset-style dialogues from Supabase:

```sql
select dialogue_file_number, data->'dialogue' as dialogue
from conversations order by dialogue_file_number;
```

### Backend API

Every request needs the `X-App-Password` header when `APP_PASSWORD` is set.

The `/api/conversations` routes also need `X-Visitor-Id`: a random id the browser creates once and keeps in
localStorage. Each visitor lists, opens and deletes only the conversations created with their own id
(stored as `owner_id`); anyone else gets 404.

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/api/settings` | Default model and agent definitions |
| `GET` | `/api/conversations` | List saved sessions |
| `POST` | `/api/conversations` | Create a session |
| `GET` | `/api/conversations/{id}` | Get a saved session |
| `DELETE` | `/api/conversations/{id}` | Delete a saved session |
| `POST` | `/api/conversations/{id}/messages` | Add a client message and generate counselor response |

## License and credits

MIT License. The license notice of the open-source code base this project started from (© 2026 Sajal Sharma) is kept in [LICENSE](LICENSE).
Counseling prototype by Gombo Khongor — see the [portfolio](https://khongor-portfolio.vercel.app/).
