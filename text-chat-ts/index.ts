import path from "node:path";
import { fileURLToPath } from "node:url";
import dotenv from "dotenv";
import OpenAI from "openai";

function getConfig() {
  const runtimeDir = path.dirname(fileURLToPath(import.meta.url));
  const projectDir =
    path.basename(runtimeDir) === "dist"
      ? path.resolve(runtimeDir, "..")
      : runtimeDir;
  const repoRoot = path.resolve(projectDir, "..");

  dotenv.config({ path: path.join(projectDir, ".env") });
  dotenv.config({ path: path.join(repoRoot, ".env") });

  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey || apiKey === "sk-your-openai-api-key-here") {
    throw new Error(
      "Missing OPENAI_API_KEY. Update the root or local .env file before running this example.",
    );
  }

  return {
    baseURL: process.env.OPENAI_BASE_URL || "https://api.openai.com/v1",
    apiKey,
    model: process.env.TEXT_CHAT_MODEL || "gpt-4.1-mini",
  };
}

async function main(): Promise<void> {
  const config = getConfig();

  const client = new OpenAI({
    apiKey: config.apiKey,
    baseURL: config.baseURL,
  });

  const prompt = "Explain in one short sentence why carrots are healthy.";

  const response = await client.chat.completions.create({
    model: config.model,
    temperature: 0,
    messages: [{ role: "user", content: prompt }],
  });
  const message = response.choices[0]?.message;
  const reasoning = (message as { reasoning?: unknown } | undefined)?.reasoning;

  console.log("Text chat example");
  console.log("-----------------");
  console.log(`Base URL: ${config.baseURL}`);
  console.log(`Model: ${response.model}`);
  console.log(`Prompt: ${prompt}`);
  console.log(`Response: ${message?.content?.trim() ?? "(empty)"}`);
  if (typeof reasoning === "string" && reasoning.trim()) {
    console.log(`Reasoning: ${reasoning.trim()}`);
  }
}

main().catch((error: unknown) => {
  console.error(error instanceof Error ? error.message : String(error));
  process.exit(1);
});
