"""⚡ FastAPI Registration course (v1.32).

Builds a real registration + login API chapter by chapter. The code shown in each chapter is read from the REAL
project in ../fastapi-registration (12 pytest tests pass). Each chapter: concept points, code from the project,
key-phrase MCQs / MSQs ("what does this phrase from the code do?") and ✍️ do-it-yourself code steps.
verify19.py runs the project's tests, checks every model answer passes its own rules and appears in the real file,
and checks the code excerpts can be found."""
from content16 import M, MS, C

COURSE = []


def F(path, start=None, end=None):
    """A code excerpt from the real project: from the line containing `start` up to (not including) the line
    containing `end`; whole file when start is None."""
    return {'path': path, 'start': start, 'end': end}


def DIY(title, file, context, code, task, sol, checks, why):
    s = C('✍️ ' + title, context, code, task, sol, checks, why)
    s['file'] = file
    return s


def CH(id, title, emoji, files, points, *steps):
    for i, s in enumerate(steps):
        s['id'] = '%s_s%d' % (id, i + 1)
    COURSE.append({'id': id, 'title': title, 'emoji': emoji, 'files': files, 'points': points, 'steps': list(steps)})


# ---------------------------------------------------------------------------------------------------
CH('fa1', 'The app, routers and /docs', '🚀', [F('app/main.py')], [
  'FastAPI() creates the application object. Uvicorn (an ASGI server) runs it: uvicorn app.main:app --reload means "module app/main.py, variable app", reloading when files change.',
  'Path operation decorators like @app.get("/health") connect an HTTP method + path to a Python function. The function\'s return value (a dict, a list, a Pydantic model) is turned into JSON automatically.',
  'FastAPI generates an OpenAPI schema from your code and serves interactive docs at /docs (Swagger UI) and /redoc. You can call every endpoint from the browser, no Postman needed.',
  'APIRouter groups endpoints (auth, users) in their own files; app.include_router() plugs each one into the app. Real projects always split routes this way.',
  'lifespan runs code once at startup (before yield) and once at shutdown (after yield): opening connections, loading ML models, creating tables in a demo.',
  'Middleware wraps every request and response. CORSMiddleware lets a browser frontend on another origin (your React app) call the API.',
],
  M('The phrase uvicorn app.main:app --reload means:', ['Run the variable app from the module app/main.py, and restart when code changes',
     'Run every Python file inside the app folder', 'Start the app in production mode with several workers', 'Compile app/main.py into an executable'], 0,
    'Before the colon: the module path (app/main.py → app.main). After it: the variable holding the FastAPI object. --reload is for development only.'),
  M('Where do you find the automatically generated interactive API docs?', ['/docs', '/swagger.json only', '/api', 'You must write them by hand in README.md'], 0,
    'FastAPI serves Swagger UI at /docs and ReDoc at /redoc, both built from the OpenAPI schema at /openapi.json.'),
  M('What does the phrase app.include_router(auth.router) do?', ['Adds every endpoint defined on auth.router to the app',
     'Imports the auth module', 'Protects the app with authentication', 'Redirects all requests to /auth'], 0,
    'Endpoints declared on an APIRouter do nothing until the router is included in the app. The router\'s prefix (/auth) and tags come with it.'),
  MS('Which statements about lifespan and middleware in main.py are true?', [
     'Code before yield in lifespan runs once when the app starts', 'Middleware runs for every request', 'lifespan runs before every request',
     'allow_origins lists which browser origins may call the API'], [0, 1, 3],
    'lifespan is startup/shutdown only. Middleware such as CORS wraps every single request. allow_origins is the allow-list of frontends.'),
  DIY('A health check endpoint', 'app/main.py', 'Load balancers and uptime monitors call GET /health to see whether the app is alive.',
'''app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)

@@''',
    'Write a GET endpoint at /health (tag it "meta") whose function health() returns {"status": "ok"}.',
    '@app.get("/health", tags=["meta"])\ndef health() -> dict[str, str]:\n    return {"status": "ok"}',
    [(r'@app\.get\("/health"', 'Use the decorator @app.get("/health").'), (r'def health\(', 'Name the function health.'),
     (r'return\{"status":"ok"\}', 'Return the dict {"status": "ok"}.')],
    'The decorator registers the route; returning a dict is enough, FastAPI converts it to JSON with status 200.'),
  DIY('Plug in the routers', 'app/main.py', 'The auth and users routers are defined in app/routers/. Nothing is reachable until they are included.',
'''app.add_middleware(CORSMiddleware, ...)

@@''',
    'Include auth.router and users.router in the app.',
    'app.include_router(auth.router)\napp.include_router(users.router)',
    [(r'app\.include_router\(auth\.router\)', 'Include auth.router with app.include_router(...).'),
     (r'app\.include_router\(users\.router\)', 'Include users.router too.')],
    'Each include_router call adds that router\'s endpoints, with its prefix and tags, to the application.'),
)

CH('fa2', 'Settings from the environment', '⚙️', [F('app/config.py')], [
  'Never hard-code secrets or database URLs. Read them from environment variables, so the same code runs on your laptop, in CI and in production with different values.',
  'pydantic-settings: a BaseSettings class reads each field from an environment variable with the same name (SECRET_KEY → secret_key) and from a .env file, converting types (an "30" string becomes the int 30).',
  'The defaults are development values only. The real SECRET_KEY lives in .env (which is in .gitignore) or in the server\'s environment.',
  '@lru_cache on get_settings() reads the environment once and returns the same object afterwards: cheap to call from anywhere.',
],
  M('With the Settings class, where does secret_key get its value in production?', ['From the SECRET_KEY environment variable (or .env file)',
     'Always from the default written in config.py', 'From the request headers', 'From the database'], 0,
    'Environment variables override the defaults. The default is a development placeholder that must be replaced.'),
  M('What does the phrase @lru_cache above get_settings() achieve?', ['Settings are created once and reused, instead of re-reading the environment every call',
     'Settings expire after 30 minutes', 'It encrypts the settings', 'It makes the function asynchronous'], 0,
    'lru_cache memoises the function: the first call builds Settings, later calls return the cached object.'),
  M('access_token_expire_minutes: int = 30 and the environment has ACCESS_TOKEN_EXPIRE_MINUTES=60. What value is used?', ['60, as an int', '30', '"60" as a string', 'An error, because the names differ in case'], 0,
    'Environment variables win over defaults, names match case-insensitively, and Pydantic converts the text "60" to the int 60.'),
  DIY('Add a setting', 'app/config.py', 'Tokens should expire after a configurable number of minutes.',
'''class Settings(BaseSettings):
    app_name: str = "Registration API"
    database_url: str = "sqlite:///./app.db"
    algorithm: str = "HS256"
    @@''',
    'Add an int setting access_token_expire_minutes with a default of 30.',
    'access_token_expire_minutes: int = 30',
    [(r'access_token_expire_minutes:int=\d+', 'Declare access_token_expire_minutes: int = 30 (a type annotation and a default).')],
    'A type annotation plus a default is all a setting needs; pydantic-settings reads ACCESS_TOKEN_EXPIRE_MINUTES and converts it to int.'),
)

CH('fa3', 'Database: engine, session, model', '🗄️', [F('app/database.py'), F('app/models.py')], [
  'The engine owns the connection pool and is created once. A Session is a short-lived unit of work: one per request.',
  'get_db is a dependency with yield: FastAPI runs the code before yield, injects the session into the endpoint, and runs the finally block after the response is sent, so the session is always closed even if the endpoint crashes.',
  'The ORM model (User) describes how data is STORED: columns, types, constraints. It is separate from the Pydantic schemas, which describe what the API accepts and returns.',
  'unique=True on email makes the database itself refuse duplicates; index=True makes looking up a user by email fast.',
  'Store only hashed_password, never the password. created_at gets a default from a function, called for each new row.',
],
  M('In get_db, why is it "yield db" and not "return db"?', ['So code after yield (closing the session) runs after the request finishes',
     'yield makes the query faster', 'return is not allowed in Python generators', 'yield creates a new database'], 0,
    'A dependency with yield works like a context manager: setup before yield, cleanup in finally after the response.'),
  M('What does the phrase unique=True on the email column guarantee?', ['The database rejects a second row with the same email, even under concurrent requests',
     'Emails are stored in lower case', 'The email is validated as a real address', 'The email cannot be empty'], 0,
    'Only the database constraint is race-proof. Lower-casing happens in the endpoint, and format validation is done by Pydantic\'s EmailStr.'),
  MS('Which statements are true?', ['The engine should be created once for the whole app', 'Each request should get its own Session',
     'The User model decides which fields the API returns', 'index=True speeds up WHERE email = ... lookups'], [0, 1, 3],
    'Which fields the API returns is decided by the response_model (UserOut), not by the ORM model.'),
  DIY('The get_db dependency', 'app/database.py', 'Write the body of the dependency that gives each request a session and always closes it.',
'''def get_db() -> Generator[Session, None, None]:
    @@''',
    'Create a session with SessionLocal(), yield it inside try, and close it in finally.',
    'db = SessionLocal()\ntry:\n    yield db\nfinally:\n    db.close()',
    [(r'db=SessionLocal\(\)', 'Create the session: db = SessionLocal()'), (r'try:', 'Wrap the yield in try:'), (r'yield db', 'Hand the session to the endpoint with yield db'),
     (r'finally:db\.close\(\)', 'Close it in a finally: block with db.close()')],
    'finally guarantees cleanup: the session is closed after the response even if the endpoint raised an exception.'),
  DIY('A unique, indexed email column', 'app/models.py', 'Login looks users up by email on every request, and two accounts must never share an email.',
'''class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    @@''',
    'Declare email as Mapped[str] with String(255), unique and indexed.',
    'email: Mapped[str] = mapped_column(String(255), unique=True, index=True)',
    [(r'email:Mapped\[str\]=mapped_column\(', 'Declare email: Mapped[str] = mapped_column(...)'), (r'unique=True', 'Add unique=True'), (r'index=True', 'Add index=True')],
    'unique=True adds a UNIQUE constraint; index=True adds an index for fast lookups (a unique constraint usually creates one too).'),
)

CH('fa4', 'Schemas and validation', '🧾', [F('app/schemas.py')], [
  'A Pydantic model used as an endpoint parameter becomes the JSON request body. FastAPI parses and validates it BEFORE your function runs.',
  'Invalid input gets an automatic 422 Unprocessable Entity response that lists every problem with its location, e.g. ["body", "password"]. You write no validation-error code yourself.',
  'Field(min_length=..., max_length=...) adds constraints; EmailStr checks the address format; @field_validator adds custom rules and can also clean values (trim spaces).',
  'Separate input and output schemas: UserCreate has a password, UserOut does not. Using UserOut as the response_model means the password hash can never leak.',
  'model_config = ConfigDict(from_attributes=True) lets Pydantic build UserOut from an ORM object by reading its attributes.',
],
  M('A client sends {"email": "asha@example.com", "full_name": "Asha Rao", "password": "short1"}. What happens?', ['422 Unprocessable Entity, because password is shorter than 8 characters',
     '201 Created', '400 Bad Request written by our code', '500 Internal Server Error'], 0,
    'Field(min_length=8) fails, so FastAPI returns 422 automatically, with loc ["body", "password"]. Our endpoint never runs (the project test test_invalid_input_is_422 checks this).'),
  M('Why does the API have both UserCreate and UserOut instead of one User schema?', ['Input needs a password, but the response must never include it',
     'Pydantic allows only 5 fields per model', 'SQLAlchemy requires two schemas', 'It makes requests faster'], 0,
    'Different shapes for input and output is a core real-world pattern: it stops secrets and internal fields from leaking.'),
  M('What does the phrase from_attributes=True enable?', ['Creating UserOut from an ORM object (user.email) instead of a dict (user["email"])',
     'Reading values from environment variables', 'Making every field optional', 'Saving the model to the database'], 0,
    'ORM objects expose attributes, not dictionary keys. from_attributes tells Pydantic to read attributes.'),
  MS('Which inputs to POST /auth/register return 422?', ['email = "not-an-email"', 'password = "onlyletters"', 'full_name = "A"', 'email = "Asha@Example.com"'], [0, 1, 2],
    'EmailStr rejects "not-an-email"; the custom validator needs a digit; min_length=2 rejects "A". Upper-case email is valid (the endpoint lower-cases it). All four cases are in the project tests.'),
  DIY('The registration request body', 'app/schemas.py', 'Declare the three fields of UserCreate with their validation.',
'''class UserCreate(BaseModel):
    @@''',
    'email must be an EmailStr; full_name a str of 2–100 characters; password a str of 8–128 characters (use Field).',
    'email: EmailStr\nfull_name: str = Field(min_length=2, max_length=100)\npassword: str = Field(min_length=8, max_length=128)',
    [(r'email:EmailStr', 'Type the email as EmailStr.'), (r'full_name:str=Field\([^)]*min_length=2', 'full_name: str = Field(min_length=2, ...)'),
     (r'password:str=Field\([^)]*min_length=8', 'password: str = Field(min_length=8, ...)')],
    'Type hints + Field constraints are the whole validation layer. FastAPI turns any failure into a 422 with clear messages.'),
  DIY('Read from ORM objects', 'app/schemas.py', 'UserOut is returned from endpoints that return a User ORM object.',
'''class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    is_active: bool
    created_at: datetime

    @@''',
    'Configure the model so it can be built from an object\'s attributes.',
    'model_config = ConfigDict(from_attributes=True)',
    [(r'model_config=ConfigDict\(from_attributes=True\)', 'Set model_config = ConfigDict(from_attributes=True).')],
    'In Pydantic v2 this replaces the old class Config: orm_mode = True.'),
)

CH('fa5', 'Password hashing and JWT', '🔐', [F('app/security.py')], [
  'Hash passwords with a slow, salted algorithm made for passwords (Argon2 or bcrypt). Fast hashes like MD5/SHA-256 can be brute-forced at billions of guesses per second.',
  'A salt is random data mixed into each hash, so two users with the same password get different hashes and precomputed "rainbow tables" are useless. pwdlib stores the salt inside the hash string.',
  'To log in you never "decrypt" a password: verify_password hashes the attempt with the same salt and compares.',
  'A JWT (JSON Web Token) is a signed JSON payload: header.payload.signature. Anyone can READ the payload (it is only base64), but nobody can CHANGE it without the secret key.',
  'Standard claims: "sub" (subject, who the token is for) and "exp" (expiry time). jwt.decode checks the signature AND the expiry, raising an error if either fails.',
],
  M('Why is Argon2 preferred over SHA-256 for storing passwords?', ['It is deliberately slow and salted, which makes brute-forcing stolen hashes impractical',
     'It can be decrypted when the user forgets the password', 'It produces shorter strings', 'SHA-256 is not available in Python'], 0,
    'Password hashes must be slow. Being able to "decrypt" would be a flaw: forgotten passwords are reset, never recovered.'),
  M('Hashing "gargey123" twice gives two different strings. Why?', ['A new random salt is used each time', 'The algorithm is broken', 'The time of day is part of the hash', 'Argon2 encrypts with a rotating key'], 0,
    'The salt is random per hash and stored inside it, so verify still works (the project test test_passwords_are_hashed_with_a_salt checks both facts).'),
  M('Which statement about the phrase payload = {"sub": subject, "exp": expire} is true?', ['Anyone holding the token can read sub and exp, but cannot change them without the secret key',
     'The payload is encrypted so nobody can read it', 'exp is checked by the browser', 'sub must be a password'], 0,
    'JWTs are signed, not encrypted. Never put secrets in the payload.'),
  MS('Which make jwt.decode fail (so decode_access_token returns None)?', ['The token has expired', 'Someone edited the payload', 'The token was signed with a different secret key', 'The token is 10 minutes old and expires after 30'], [0, 1, 2],
    'An expired token, a modified payload and a wrong key all fail verification. A valid token within its lifetime decodes fine.'),
  DIY('Create the token', 'app/security.py', 'Finish create_access_token: build the payload with the subject and expiry, then sign it.',
'''def create_access_token(subject: str, expires_minutes: int | None = None) -> str:
    minutes = expires_minutes if expires_minutes is not None else settings.access_token_expire_minutes
    expire = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    @@''',
    'Make payload = {"sub": subject, "exp": expire} and return jwt.encode(...) using settings.secret_key and settings.algorithm.',
    'payload = {"sub": subject, "exp": expire}\nreturn jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)',
    [(r'"sub":subject', 'Put the subject under the "sub" key.'), (r'"exp":expire', 'Put the expiry under the "exp" key.'),
     (r'return jwt\.encode\(payload,settings\.secret_key,algorithm=settings\.algorithm\)', 'Return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm).')],
    'jwt.encode signs the payload with the secret key; exp as a datetime is converted to a timestamp automatically.'),
)

CH('fa6', 'The register endpoint', '📝', [F('app/routers/auth.py', None, '@router.post("/login"')], [
  'APIRouter(prefix="/auth", tags=["auth"]) puts every route in this file under /auth and groups them in /docs.',
  'status_code=status.HTTP_201_CREATED: creating a resource should return 201, not the default 200. The status module gives named constants instead of magic numbers.',
  'response_model=UserOut filters and validates what goes out: the endpoint returns the ORM User, but the client only ever sees UserOut\'s fields.',
  'Parameters are injected by type: a Pydantic model (user_in: UserCreate) is the JSON body, db: DbSession comes from get_db, background_tasks: BackgroundTasks is provided by FastAPI.',
  'raise HTTPException(status_code=409, detail=...) stops the request and returns a JSON error. 409 Conflict fits "this email already exists".',
  'Check-then-insert has a race: two simultaneous requests can both pass the check. The unique constraint catches the second (IntegrityError): roll back and return 409.',
  'BackgroundTasks run after the response is sent: perfect for a welcome email that should not slow down registration.',
],
  M('What does the phrase status_code=status.HTTP_201_CREATED change?', ['A successful registration responds with 201 Created instead of 200 OK',
     'Only 201 responses are allowed from this endpoint', 'It creates the user in the database', 'Errors are returned as 201'], 0,
    'It sets the default success status. Raising HTTPException still returns its own status (409, 422 ...).'),
  M('The endpoint returns a User ORM object that has hashed_password. Why is the hash not in the JSON response?', ['response_model=UserOut only includes UserOut\'s fields',
     'SQLAlchemy hides columns that contain "password"', 'FastAPI removes every string longer than 50 characters', 'db.refresh() deletes it'], 0,
    'response_model is the output filter. The project test test_register_returns_201_and_hides_password asserts the hash never appears.'),
  M('Why is there a try/except IntegrityError around db.commit() even though the code already checked for an existing email?', ['Two requests at the same moment can both pass the check; the unique constraint catches the second',
     'IntegrityError means the password is weak', 'commit() always raises IntegrityError the first time', 'It is required by FastAPI'], 0,
    'Only the database constraint is safe under concurrency. Roll back the failed transaction and return the same 409.'),
  M('What does the phrase background_tasks.add_task(send_welcome_email, ...) mean?', ['Run send_welcome_email after the response has been sent',
     'Send the email in a separate server', 'Run it before the user is saved', 'Retry the email every hour'], 0,
    'BackgroundTasks run in the same process after the response. For heavy or must-not-lose jobs, real projects use a task queue (Celery, RQ, Arq).'),
  MS('Registering the same email twice: which are true?', ['The second request gets 409', 'The detail is "Email already registered"', 'The second request gets 422', 'Only one row exists in the users table'], [0, 1, 3],
    '422 is for invalid input; a duplicate is valid input that conflicts with existing data, so 409 (checked by test_duplicate_email_is_409).'),
  DIY('The route decorator', 'app/routers/auth.py', 'Declare the registration route on the router.',
'''router = APIRouter(prefix="/auth", tags=["auth"])

@@
def register(user_in: UserCreate, db: DbSession, background_tasks: BackgroundTasks) -> User:''',
    'POST /register, responding with the UserOut model and status 201 (use the status module).',
    '@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)',
    [(r'@router\.post\("/register"', 'Use @router.post("/register", ...) (the /auth prefix comes from the router).'),
     (r'response_model=UserOut', 'Set response_model=UserOut.'), (r'status_code=(status\.HTTP_201_CREATED|201)', 'Set status_code=status.HTTP_201_CREATED.')],
    'The router prefix makes the full path /auth/register.'),
  DIY('Reject duplicate emails', 'app/routers/auth.py', 'Before creating the user, stop if the email is already registered.',
'''    email = user_in.email.lower()
    @@
    user = User(email=email, full_name=user_in.full_name, hashed_password=hash_password(user_in.password))''',
    'If a user with this email exists (db.scalar(select(User).where(...))), raise HTTPException with status 409 and detail "Email already registered".',
    'if db.scalar(select(User).where(User.email == email)):\n    raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")',
    [(r'select\(User\)\.where\(User\.email==email\)', 'Look the user up with select(User).where(User.email == email).'),
     (r'raise HTTPException\((status_code=)?(status\.HTTP_409_CONFLICT|409)', 'raise HTTPException(status_code=status.HTTP_409_CONFLICT, ...)'),
     (r'detail="Email already registered"', 'Use detail="Email already registered".')],
    'Raising HTTPException ends the request immediately with that status and a JSON body {"detail": ...}.'),
  DIY('Queue the welcome email', 'app/routers/auth.py', 'The user is saved and refreshed. Schedule the welcome email without making the client wait.',
'''    db.refresh(user)
    @@
    return user''',
    'Add send_welcome_email as a background task with the user\'s email and full name.',
    'background_tasks.add_task(send_welcome_email, user.email, user.full_name)',
    [(r'background_tasks\.add_task\(send_welcome_email,user\.email,user\.full_name\)', 'Call background_tasks.add_task(send_welcome_email, user.email, user.full_name).')],
    'add_task takes the function first, then its arguments. It runs after the 201 response is sent.'),
)

CH('fa7', 'Logging in', '🔑', [F('app/routers/auth.py', '@router.post("/login"')], [
  'OAuth2PasswordRequestForm reads FORM fields username and password (the OAuth2 "password flow" standard). That is what the 🔒 Authorize button in /docs sends. We use the email as the username.',
  'Annotated[OAuth2PasswordRequestForm, Depends()] with an empty Depends() means "build this class from the request".',
  'Wrong email and wrong password return the SAME 401 message, so attackers cannot discover which emails are registered (user enumeration).',
  '401 responses for bearer auth include the header WWW-Authenticate: Bearer, as the HTTP standard expects.',
  'On success, return {"access_token": ..., "token_type": "bearer"}; the client sends it back as Authorization: Bearer <token>.',
],
  M('Why does login use form fields username and password instead of a JSON body?', ['It follows the OAuth2 password flow, which /docs\' Authorize button uses',
     'FastAPI cannot read JSON bodies', 'Form data is encrypted and JSON is not', 'Passwords are not allowed in JSON'], 0,
    'Both are equally (un)encrypted; HTTPS protects them. The form is the OAuth2 standard, so tools and /docs work out of the box.'),
  M('Why do "unknown email" and "wrong password" give exactly the same response?', ['So attackers cannot find out which emails have accounts',
     'Because the code cannot tell them apart', 'To make the response faster', 'HTTP does not allow two different 401 messages'], 0,
    'Different messages would leak which emails exist. test_wrong_password_and_unknown_user_look_the_same checks this.'),
  M('What does the phrase Depends() (with nothing inside) mean in Annotated[OAuth2PasswordRequestForm, Depends()]?', ['Use the class itself as the dependency and build it from the request',
     'Skip this parameter', 'Depend on the database', 'Make the parameter optional'], 0,
    'An empty Depends() reuses the type as the dependency: FastAPI calls OAuth2PasswordRequestForm with the form fields.'),
  DIY('Reject bad credentials', 'app/routers/auth.py', 'user may be None (no such email). Reject the login unless the password matches.',
'''    user = db.scalar(select(User).where(User.email == form.username.lower()))
    @@
    return Token(access_token=create_access_token(user.email))''',
    'If user is None or the password does not verify, raise a 401 HTTPException with detail "Incorrect email or password" and the header WWW-Authenticate: Bearer.',
    'if user is None or not verify_password(form.password, user.hashed_password):\n    raise HTTPException(\n        status_code=status.HTTP_401_UNAUTHORIZED,\n        detail="Incorrect email or password",\n        headers={"WWW-Authenticate": "Bearer"},\n    )',
    [(r'user is None or not verify_password\(form\.password,user\.hashed_password\)', 'Check: if user is None or not verify_password(form.password, user.hashed_password):'),
     (r'(status_code=)?(status\.HTTP_401_UNAUTHORIZED|401)', 'Use status_code=status.HTTP_401_UNAUTHORIZED.'),
     (r'detail="Incorrect email or password"', 'Use the detail "Incorrect email or password".'),
     (r'headers=\{"WWW-Authenticate":"Bearer"\}', 'Add headers={"WWW-Authenticate": "Bearer"}.')],
    'Checking "user is None" first also avoids calling verify_password on a missing user.'),
)

CH('fa8', 'Dependencies and protected routes', '🛡️', [F('app/deps.py'), F('app/routers/users.py')], [
  'Dependency injection: an endpoint declares what it needs (a DB session, the current user) and FastAPI calls the right functions to provide it, per request.',
  'Annotated[Session, Depends(get_db)] attaches "how to get it" to a type. Saving it as DbSession lets every endpoint write db: DbSession: no repetition, easy to change.',
  'Dependencies can depend on other dependencies: get_current_user needs the token (oauth2_scheme) and a session (get_db). FastAPI resolves the whole chain, and caches each dependency once per request.',
  'OAuth2PasswordBearer(tokenUrl="/auth/login") reads Authorization: Bearer <token>, returns 401 if it is missing, and adds the 🔒 Authorize button to /docs.',
  'Protecting a route is one parameter: current_user: CurrentUser. If the token is missing, invalid or expired, get_current_user raises 401 and the endpoint body never runs.',
],
  M('What does the phrase DbSession = Annotated[Session, Depends(get_db)] give you?', ['A reusable type: any parameter typed DbSession receives a session from get_db',
     'A new database table', 'A global session shared by all requests', 'A session that never closes'], 0,
    'Annotated carries the dependency with the type. Each request still gets its own session from get_db.'),
  M('GET /users/me is called without an Authorization header. What happens?', ['401: OAuth2PasswordBearer rejects it before read_me runs',
     '200 with an empty user', '422 because a parameter is missing', '500 because current_user is None'], 0,
    'The bearer scheme raises 401 Not authenticated. The project test test_me_requires_a_valid_token checks missing, garbage and expired tokens.'),
  M('What does tokenUrl="/auth/login" in OAuth2PasswordBearer do?', ['Tells the docs where to send username/password to get a token',
     'Automatically creates the /auth/login endpoint', 'Redirects unauthenticated users to /auth/login', 'Validates tokens by calling /auth/login'], 0,
    'It is documentation metadata for the OpenAPI schema and the Authorize button. You still write the login endpoint yourself.'),
  MS('Which statements about get_current_user are true?', ['It depends on oauth2_scheme and get_db', 'It raises 401 when the token\'s user no longer exists',
     'It runs once per application start', 'Any endpoint can require login by adding a CurrentUser parameter'], [0, 1, 3],
    'Dependencies run per request, not once per app start.'),
  DIY('A reusable DB dependency type', 'app/deps.py', 'Avoid writing db: Session = Depends(get_db) in every endpoint.',
'''from app.database import get_db

@@''',
    'Define DbSession as an Annotated Session whose dependency is get_db.',
    'DbSession = Annotated[Session, Depends(get_db)]',
    [(r'DbSession=Annotated\[Session,Depends\(get_db\)\]', 'Write DbSession = Annotated[Session, Depends(get_db)].')],
    'This is the style the FastAPI docs recommend since Annotated support landed.'),
  DIY('A protected endpoint', 'app/routers/users.py', 'Return the logged-in user at GET /users/me.',
'''router = APIRouter(prefix="/users", tags=["users"])

@@''',
    'Write a GET /me route with response_model=UserOut; the function read_me takes current_user: CurrentUser and returns it.',
    '@router.get("/me", response_model=UserOut)\ndef read_me(current_user: CurrentUser) -> User:\n    return current_user',
    [(r'@router\.get\("/me"', 'Use @router.get("/me", ...)'), (r'response_model=UserOut', 'Set response_model=UserOut.'),
     (r'current_user:CurrentUser', 'Take a parameter current_user: CurrentUser.'), (r'return current_user', 'Return current_user.')],
    'The CurrentUser parameter is the whole security check: FastAPI runs get_current_user before the body.'),
)

CH('fa9', 'Testing the API', '🧪', [F('tests/test_auth.py', None, 'def test_duplicate_email_is_409')], [
  'TestClient sends real HTTP requests to the app in memory, no server needed. Use it with pytest.',
  'app.dependency_overrides[get_db] = override_get_db swaps the real database for a test database: the same endpoints, a throwaway DB. This is why dependencies make code testable.',
  'An in-memory SQLite database with StaticPool is fresh, fast and shared by every connection in the test.',
  'A pytest fixture creates the tables, overrides the dependency, yields the client, then clears the override and drops the tables, so every test starts clean.',
  'Test the edges, not just the happy path: duplicates (409), invalid input (422), wrong password (401), missing and expired tokens (401), and that the hash never leaks.',
],
  M('What does the phrase app.dependency_overrides[get_db] = override_get_db do?', ['Every endpoint that depends on get_db receives override_get_db\'s session instead',
     'Deletes get_db from the app', 'Runs get_db twice', 'Makes the tests use the production database'], 0,
    'Overrides replace a dependency everywhere it is used, without touching the endpoint code.'),
  M('Why does the fixture call app.dependency_overrides.clear() after yield?', ['So one test\'s override does not leak into other tests or code',
     'To delete all users from production', 'Because TestClient requires it before sending requests', 'To restart the server'], 0,
    'Fixture teardown restores the global app object to its normal state.'),
  MS('Which situations do the project\'s tests check?', ['Duplicate email returns 409', 'An expired token is rejected with 401', 'The response never contains the password hash', 'The welcome email reaches a real inbox'], [0, 1, 2],
    'The welcome email is only logged in this project; a real email would be mocked in tests.'),
  DIY('Swap in the test database', 'tests/test_auth.py', 'Inside the client fixture, make every endpoint use the test session.',
'''@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    @@
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()''',
    'Override the get_db dependency with override_get_db.',
    'app.dependency_overrides[get_db] = override_get_db',
    [(r'app\.dependency_overrides\[get_db\]=override_get_db', 'Write app.dependency_overrides[get_db] = override_get_db.')],
    'The key is the original dependency function; the value is its replacement.'),
)
