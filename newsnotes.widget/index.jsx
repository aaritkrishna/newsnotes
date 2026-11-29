import { run } from "uebersicht";

export const command =
  "/usr/bin/python3 $HOME/Documents/newsnotes/fetch.py";

// 5 minutes in milliseconds
export const refreshFrequency = 5 * 60 * 1000;

// where the board is positioned on the screen and its width, fonts to give handwritten look
export const className = `
  top: 30px;
  left: 30px;
  width: 760px;
  font-family: "Marker Felt", "Chalkboard SE", sans-serif;
`;

// colors for the notes, in order of appearance
const COLORS = ["#fff59d", "#ffcc80", "#a5d6a7", "#90caf9", "#f48fb1"];

const styles = {
  board: {
    display: "flex",
    flexWrap: "wrap",
    gap: "18px",
  },
  note: (i) => ({
    width: "170px",
    minHeight: "170px",
    padding: "14px",
    boxSizing: "border-box",
    background: COLORS[i % COLORS.length],
    color: "#333",
    boxShadow: "3px 4px 10px rgba(0, 0, 0, 0.35)",
    //slight angles because they look better that way, like a real corkboard
    transform: `rotate(${[-2, 1.5, -1, 2, 0.5][i % 5]}deg)`,
    display: "flex",
    flexDirection: "column",
  }),
  title: {
    fontSize: "15px",
    fontWeight: "bold",
    margin: "0 0 8px",
  },
  description: {
    fontSize: "12px",
    lineHeight: 1.35,
    margin: 0,
    flexGrow: 1,
  },
  link: {
    marginTop: "10px",
    fontSize: "11px",
    color: "#1a4fa0",
    textDecoration: "underline",
  },
  message: {
    color: "salmon",
    fontFamily: "Menlo, monospace",
    fontSize: "11px",
    whiteSpace: "pre-wrap",
  },
};

// Open a story in the default browser. The link comes from the internet,
// so only allow web links and quote it safely before it reaches the shell.
// thank you SQL injection video course i took when i was 15 to teach me how to not get hacked by a malicious link
const openLink = (link) => {
  if (!/^https?:\/\//.test(link)) return;
  run(`open '${link.replace(/'/g, "'\\''")}'`);
};

export const render = ({ output, error }) => {
  if (error) {
    return <pre style={styles.message}>{String(error)}</pre>;
  }

  let data;
  try {
    data = JSON.parse(output);
  } catch (e) {
    return <pre style={styles.message}>Couldn't read the stories: {String(e)}</pre>;
  }

  if (!data || !data.stories || data.stories.length === 0) {
    return <div style={styles.note(0)}>No stories yet. Connect to Wi-Fi and they'll show up soon.</div>;
  }

  return (
    <div style={styles.board}>
      {data.stories.map((story, i) => (
        <a
          key={story.link || i}
          href={story.link}
          onClick={(e) => {
            e.preventDefault();
            openLink(story.link);
          }}
          style={{ ...styles.note(i), textDecoration: "none", cursor: "pointer" }}
        >
          <p style={styles.title}>{story.title}</p>
          <p style={styles.description}>{story.description}</p>
          <span style={styles.link}>Read on NPR →</span>
        </a>
      ))}
    </div>
  );
};