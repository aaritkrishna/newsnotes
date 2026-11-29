export const command =
  "/usr/bin/python3 $HOME/Documents/newsnotes/fetch.py";

// 5 minutes, in milliseconds
export const refreshFrequency = 5 * 60 * 1000;

export const className = `
    top: 20px;
    left: 20px;
    color: red;
    font: 11px Menlo, monospace;
`;

export const render = ({ output, error }) =>
  error ? <pre style={{ color: "salmon" }}>{String(error)}</pre> : <pre>{output}</pre>;