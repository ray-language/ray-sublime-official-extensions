#!/usr/bin/env node
// TODOs' service: an extension's own program (PLAN.md 9.4, F2), in Node, with
// nothing but the standard library.
//
// It speaks the editor's service protocol — JSON-RPC over stdio with
// Content-Length framing — and finds TODO and FIXME comments:
//
//   the command todos.find     marks them in the file it was run on, as
//                              problems (ray/publishDiagnostics, "info")
//   the save event             marks them again
//   the tool list_todos        lists them for the agent
//   the mention @todos         the ones of the file the question is about
//
// It asks the editor for the text (ray/readFile): the buffer when the file is
// open, so unsaved TODOs count.
"use strict";

let buffer = Buffer.alloc(0);
let nextId = 1;
const waiting = new Map();
// The file the last command or save was about, for @todos.
let lastPath = "";

function say(message) {
    const body = Buffer.from(JSON.stringify(message), "utf8");
    process.stdout.write("Content-Length: " + body.length + "\r\n\r\n");
    process.stdout.write(body);
}

function reply(id, result) { say({ jsonrpc: "2.0", id, result }); }
function fail(id, message) { say({ jsonrpc: "2.0", id, error: { code: 1, message } }); }
function tell(method, params) { say({ jsonrpc: "2.0", method, params }); }

// Asks the editor for a file's text; `then` gets it, or the error.
function readFile(path, then) {
    const id = nextId++;
    waiting.set(id, then);
    say({ jsonrpc: "2.0", id, method: "ray/readFile", params: { path } });
}

function todosIn(text) {
    const found = [];
    text.split("\n").forEach((line, n) => {
        const m = /\b(TODO|FIXME)\b[:\s]*(.*)$/.exec(line);
        if (m) found.push({ line: n, character: m.index, end: line.length, kind: m[1], text: m[2].trim() });
    });
    return found;
}

function mark(path, then) {
    lastPath = path;
    readFile(path, (err, text) => {
        if (err) return then(err);
        const found = todosIn(text);
        tell("ray/publishDiagnostics", {
            path,
            diagnostics: found.map((t) => ({
                range: { start: { line: t.line, character: t.character }, end: { line: t.line, character: t.end } },
                severity: 3,
                message: t.kind + ": " + (t.text || "(nothing said)"),
            })),
        });
        then(null, found);
    });
}

function listing(path, found) {
    if (!found.length) return "No TODOs in " + path + ".";
    return found.map((t) => path + ":" + (t.line + 1) + "  " + t.kind + ": " + t.text).join("\n");
}

function heard(msg) {
    const { id, method, params } = msg;
    if (!method) {
        const then = waiting.get(id);
        if (!then) return;
        waiting.delete(id);
        if (msg.error) then(msg.error.message);
        else then(null, (msg.result && msg.result.text) || "");
        return;
    }
    if (method === "initialize") {
        reply(id, { capabilities: {} });
    } else if (method === "ray/runCommand") {
        const path = params && params.context && params.context.path;
        if (!path) return fail(id, "TODOs needs a file: run it from one");
        mark(path, (err, found) => {
            if (err) return fail(id, err);
            tell("ray/setStatus", { text: found.length === 1 ? "1 TODO" : found.length + " TODOs" });
            reply(id, null);
        });
    } else if (method === "ray/didSave") {
        mark(params.path, () => {});
    } else if (method === "ray/callTool") {
        const path = params && params.arguments && params.arguments.path;
        readFile(path, (err, text) => {
            if (err) return reply(id, { content: [{ type: "text", text: err }], isError: true });
            reply(id, { content: [{ type: "text", text: listing(path, todosIn(text)) }] });
        });
    } else if (method === "ray/resolveMention") {
        // The file the reader is in, as the editor says; the last one looked
        // at when it says none.
        const path = (params && params.path) || lastPath;
        if (!path) return reply(id, { text: "No file is open to look for TODOs in." });
        readFile(path, (err, text) => reply(id, { text: err || listing(path, todosIn(text)) }));
    } else if (method === "shutdown") {
        reply(id, null);
    } else if (method === "exit") {
        process.exit(0);
    } else if (id !== undefined) {
        say({ jsonrpc: "2.0", id, error: { code: -32601, message: "not supported: " + method } });
    }
}

process.stdin.on("data", (chunk) => {
    buffer = Buffer.concat([buffer, chunk]);
    for (;;) {
        const end = buffer.indexOf("\r\n\r\n");
        if (end < 0) return;
        const head = buffer.slice(0, end).toString("utf8");
        const m = /content-length:\s*(\d+)/i.exec(head);
        const length = m ? Number(m[1]) : -1;
        if (length < 0 || buffer.length < end + 4 + length) return;
        const body = buffer.slice(end + 4, end + 4 + length).toString("utf8");
        buffer = buffer.slice(end + 4 + length);
        try { heard(JSON.parse(body)); } catch (e) { process.stderr.write("bad message: " + e.message + "\n"); }
    }
});
process.stdin.on("end", () => process.exit(0));
