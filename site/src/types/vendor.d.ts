/** Minimal declarations for the APIs used here, without adding @types dependencies. */
declare module 'node:path' {
  export function join(...paths: string[]): string;
  export const posix: {
    join(...paths: string[]): string;
    normalize(path: string): string;
    dirname(path: string): string;
    basename(path: string, suffix?: string): string;
  };
}
declare module 'node:fs' {
  export function readFileSync(path: string, encoding: 'utf8'): string;
  export function readdirSync(path: string): string[];
  export function existsSync(path: string): boolean;
}
declare module 'node:url' {
  export function fileURLToPath(url: URL | string): string;
}
declare module 'markdown-it' {
  export interface Token {
    type: string;
    tag: string;
    content: string;
    children: Token[] | null;
    map: [number, number] | null;
    attrs: [string, string][] | null;
    attrGet(name: string): string | null;
    attrSet(name: string, value: string): void;
  }
  interface Options { html?: boolean; linkify?: boolean; typographer?: boolean }
  export default class MarkdownIt {
    constructor(options?: Options);
    options: Options;
    parse(source: string, env: object): Token[];
    parseInline(source: string, env: object): Token[];
    render(source: string): string;
    core: { ruler: { push(name: string, rule: (state: { tokens: Token[] }) => void): void } };
    renderer: {
      rules: Record<string, (...args: unknown[]) => string>;
      render(tokens: Token[], options: Options, env: object): string;
    };
  }
}
