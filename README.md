# Pose Gallery Skill for Muse

A Muse skill that connects to the AI Pose & Character Gallery remote MCP
(https://ai-pose-gallery.anhao.app/mcp, no account or API key required) so your
agent can search 1,000 character cards, 1,439 poses, 3,224 costumes and 1,499
portrait/hairstyle references, then compose image-generation prompts with real
reference images instead of guessing.

## Usage

```bash
python3 bin/pose.py get_gallery_stats '{}'
python3 bin/pose.py search_costumes '{"query":"旗袍","limit":3}'
python3 bin/pose.py search_poses '{"query":"俯视","limit":2}'
```

Search supports Chinese and English queries; SFW filtering is on by default.
Download the returned `image_url` and pass it to your image model as a reference.

## License

MIT. Reference images belong to their original creators; personal AI reference
use only, no commercial resale or redistribution.
