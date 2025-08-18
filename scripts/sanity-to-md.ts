// TypeScript tool for converting Sanity content to Markdown files
// Description: Automated script for converting or exporting Sanity content to Markdown files.
// This can be added to your build process or run manually as needed.


import { createClient, type SanityClient } from "@sanity/client";
import toMarkdown from "@sanity/block-content-to-markdown";
import * as fs from "fs";
import * as dotenv from "dotenv";

// Load environment variables from .env file
dotenv.config();

const projectId = process.env.NEXT_PUBLIC_SANITY_PROJECT_ID;
const dataset = process.env.NEXT_PUBLIC_SANITY_DATASET;
const token = process.env.SANITY_API_READ_TOKEN;

if (!projectId || !dataset || !token) {
  console.error(
    "Missing environment variables. Make sure NEXT_PUBLIC_SANITY_PROJECT_ID, NEXT_PUBLIC_SANITY_DATASET, and SANITY_API_READ_TOKEN are set in your .env file."
  );
  process.exit(1);
}

const client: SanityClient = createClient({
  projectId,
  dataset,
  apiVersion: "2025-08-17",
  useCdn: false,
  token,
});

const outputDir = "md-posts";

async function fetchAndWritePosts() {
  console.log("Fetching posts from Sanity...");

  const posts = await client.fetch<any[]>(`*[_type == "post"]{
    title,
    slug,
    body
  }`);

  if (!posts || posts.length === 0) {
    console.log("No posts found.");
    return;
  }

  console.log(`Found ${posts.length} posts. Converting to Markdown...`);

  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir);
    console.log(`Created directory: ${outputDir}`);
  }

  for (const post of posts) {
    if (!post.slug || !post.slug.current) {
      console.warn(`Skipping post without a slug: ${post.title}`);
      continue;
    }

    const serializers = {
      types: {
        code: (props: any) => {
          const { code, language, filename } = props.node;
          const lang = language || 'text';
          const filenameHeader = filename ? `// ${filename}\n` : '';
          return `\`\`\`${lang}\n${filenameHeader}${code}\n\`\`\``;
        }
      }
    };

    const markdown = toMarkdown(post.body, { serializers });
    const content = `# ${post.title}\n\n${markdown}`;
    const filename = `${outputDir}/${post.slug.current}.md`;

    fs.writeFileSync(filename, content);
    console.log(`- Wrote ${filename}`);
  }

  console.log("\nDone!");
}

fetchAndWritePosts().catch((err) => {
  console.error("An error occurred:", err);
  process.exit(1);
});
