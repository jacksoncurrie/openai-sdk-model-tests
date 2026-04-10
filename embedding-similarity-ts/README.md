# Embedding Similarity TS

Compares one source sentence against several candidate sentences using the embeddings endpoint, then ranks them by cosine similarity.

```bash
npm install
npm build
npm start
```

Dev mode:

```bash
npm run dev
```

You can use variables for the local env:

```bash
cp example.env .env # To use local environment variables
```

Config precedence:

- shell-passed env vars
- this folder's [.env](./.env)
- the root [.env](../.env)
