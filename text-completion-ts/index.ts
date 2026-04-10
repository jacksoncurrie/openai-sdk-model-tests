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
    model: process.env.TEXT_COMPLETION_MODEL || "gpt-3.5-turbo-instruct",
  };
}

async function main(): Promise<void> {
  const config = getConfig();

  const client = new OpenAI({
    apiKey: config.apiKey,
    baseURL: config.baseURL,
  });

  const prompt = "I like soup because";

  const response = await client.completions.create({
    model: config.model,
    prompt,
    temperature: 0,
    max_tokens: 1024,
  });

  console.log("Text completion example");
  console.log("-----------------------");
  console.log(`Base URL: ${config.baseURL}`);
  console.log(`Model: ${response.model}`);
  console.log(`Prompt: ${prompt}`);
  console.log(`Completion: ${response.choices[0]?.text?.trim() ?? "(empty)"}`);
}

main().catch((error: unknown) => {
  console.error(error instanceof Error ? error.message : String(error));
  process.exit(1);
});
