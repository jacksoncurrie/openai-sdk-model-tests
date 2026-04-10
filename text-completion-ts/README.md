# Text Completion TS

Calls the completions endpoint with a prompt and prints the returned completion text.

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
