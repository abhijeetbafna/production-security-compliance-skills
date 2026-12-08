# Language & Framework Security Patterns

Quick reference of unsafe patterns to flag—and safe replacements—across common web, backend, and systems stacks.

## JavaScript & TypeScript

### Node.js / Express
```javascript
// UNSAFE: arbitrary code / command execution
eval(userInput);
new Function("return " + userInput)();
child_process.exec(`ping ${host}`);

// SAFE: pass arguments as an array
child_process.spawn("ping", ["-c", "2", host]);

// UNSAFE: missing security headers, body limits, and open CORS
const app = express();
app.use(express.json());
app.use(cors({ origin: "*", credentials: true })); // Browsers reject or expose data

// SAFE
app.use(helmet());
app.use(express.json({ limit: "100kb" }));
app.use(cors({ origin: ["https://app.example.com"], credentials: true }));
```

### React & Next.js
```jsx
// UNSAFE: XSS via raw HTML or javascript: URLs
<div dangerouslySetInnerHTML={{ __html: userBio }} />
<a href={userWebsite}>Website</a> // Attacker can pass "javascript:alert(1)"

// SAFE: sanitize HTML with DOMPurify and allow only http(s) URLs
<div dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(userBio) }} />
```
- **Next.js Server Actions & API Routes**: Never assume the UI hides an action. Every exported Server Action and API route must verify the user's session, role, and resource ownership, and validate input with a schema (such as Zod).

## Python

### Django
- Never use `User.objects.raw(f"... {name} ...")` — pass parameters: `User.objects.raw("... %s", [name])`.
- Never ship with `DEBUG = True`, `ALLOWED_HOSTS = ["*"]`, or a hardcoded `SECRET_KEY`.
- Avoid `@csrf_exempt` on session-authenticated endpoints.

### Flask & FastAPI
- Never run `app.run(debug=True)` in production (exposes an interactive debugger).
- Never pass user input into `render_template_string(f"Hello {name}")` (Server-Side Template Injection).
- In FastAPI, enforce auth dependencies (`Depends(get_current_user)`) on every private route and validate file paths against `os.path.realpath` before calling `FileResponse`.

## Java (Spring Boot)
- Use parameterized queries (`PreparedStatement` or JPA named parameters) instead of string concatenation.
- Disable XML external entities (`disallow-doctype-decl = true`) on `DocumentBuilderFactory`.
- Avoid `ObjectInputStream.readObject()` on untrusted bytes (unsafe deserialization); use JSON with strict DTOs.
- Lock down Spring Security routes (`anyRequest().authenticated()`) and never expose all Actuator endpoints (`management.endpoints.web.exposure.include=*`) publicly.

## PHP
- Use PDO prepared statements (`$pdo->prepare(...)`), never string concatenation in SQL.
- Never pass user input to `include()`, `require()`, `eval()`, `extract()`, or `unserialize()`.
- Use `hash_equals()` or `password_verify()` instead of loose `==` comparisons on secrets or passwords.

## Go
- Avoid `exec.Command("sh", "-c", userInput)`; pass binary and arguments separately: `exec.Command("ping", userInput)`.
- Use parameterized SQL (`db.Query("SELECT ... WHERE id = $1", id)`).
- Never set `InsecureSkipVerify: true` on `tls.Config` in production.
- Check cleaned paths (`filepath.Clean`) remain inside the base directory before opening files.

## Ruby on Rails
- Use parameterized `.where("name = ?", params[:name])` instead of string interpolation.
- Use strong parameters (`params.require(:user).permit(:name, :email)`) to prevent mass assignment.
- Use `YAML.safe_load` instead of `YAML.load`, and validate redirect targets instead of `redirect_to params[:url]`.

## Rust
- Document why every `unsafe` block is memory-safe.
- Use `.checked_add()` / `.checked_mul()` for financial or quota math to prevent integer overflow.
- Avoid `.unwrap()` on untrusted or external data in request handlers; return `Result` errors cleanly.
