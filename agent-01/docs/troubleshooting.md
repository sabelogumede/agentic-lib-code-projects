# Troubleshooting Guide

This guide helps you resolve common issues when working with the Agent Project.

## Table of Contents

- [Installation Issues](#installation-issues)
- [Configuration Issues](#configuration-issues)
- [Runtime Errors](#runtime-errors)
- [API Issues](#api-issues)
- [Performance Issues](#performance-issues)
- [Development Issues](#development-issues)

---

## Installation Issues

### Issue: "python: command not found"

**Symptoms:**
```bash
$ python main.py
bash: python: command not found
```

**Solutions:**

1. **Try `python3`** instead:
   ```bash
   python3 main.py
   ```

2. **Install Python**:
   - **Ubuntu/Debian**: `sudo apt install python3`
   - **macOS**: `brew install python3`
   - **Windows**: Download from [python.org](https://python.org)

3. **Create alias** (Linux/Mac):
   ```bash
   echo "alias python=python3" >> ~/.bashrc
   source ~/.bashrc
   ```

---

### Issue: "No module named 'openai'"

**Symptoms:**
```python
ModuleNotFoundError: No module named 'openai'
```

**Solutions:**

1. **Ensure virtual environment is activated**:
   ```bash
   # Check if (venv) appears in prompt
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   pip list | grep openai
   ```

4. **Reinstall if needed**:
   ```bash
   pip uninstall openai
   pip install openai>=1.0.0
   ```

---

### Issue: "Permission denied" on Linux/Mac

**Symptoms:**
```bash
$ python main.py
Permission denied
```

**Solutions:**

1. **Don't use sudo with pip in virtual environment**:
   ```bash
   # Wrong
   sudo pip install -r requirements.txt
   
   # Right
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Fix file permissions**:
   ```bash
   chmod +x main.py
   ```

---

## Configuration Issues

### Issue: "OpenAI API key not found"

**Symptoms:**
```python
openai.AuthenticationError: No API key provided
```

**Solutions:**

1. **Check `.env` file exists**:
   ```bash
   ls -la .env
   # If missing:
   cp .env.example .env
   ```

2. **Verify API key format**:
   ```bash
   # .env file should look like:
   OPENAI_API_KEY=sk-proj-abc123xyz...
   
   # No spaces, no quotes needed
   ```

3. **Check environment variable**:
   ```bash
   # Linux/Mac
   echo $OPENAI_API_KEY
   
   # Windows
   echo %OPENAI_API_KEY%
   ```

4. **Manually set (temporary)**:
   ```bash
   # Linux/Mac
   export OPENAI_API_KEY="your-key-here"
   
   # Windows
   set OPENAI_API_KEY=your-key-here
   ```

5. **Verify key is valid**:
   - Go to [OpenAI Platform](https://platform.openai.com/api-keys)
   - Check if key exists and is active
   - Create new key if needed

---

### Issue: "Module import errors"

**Symptoms:**
```python
ModuleNotFoundError: No module named 'config'
ModuleNotFoundError: No module named 'src'
```

**Solutions:**

1. **Run from project root**:
   ```bash
   # Make sure you're in agent-01/
   pwd  # Should show .../agent-01
   python main.py
   ```

2. **Add to Python path** (if needed):
   ```bash
   export PYTHONPATH="${PYTHONPATH}:$(pwd)"
   ```

3. **Check `__init__.py` files exist**:
   ```bash
   ls config/__init__.py
   ls src/__init__.py
   ls utils/__init__.py
   ```

---

## Runtime Errors

### Issue: "AuthenticationError: Incorrect API key"

**Symptoms:**
```python
openai.AuthenticationError: Incorrect API key provided
```

**Solutions:**

1. **Verify API key** is correct in `.env`:
   ```bash
   cat .env
   # Should show: OPENAI_API_KEY=sk-...
   ```

2. **Check for extra spaces**:
   ```bash
   # Wrong
   OPENAI_API_KEY = sk-abc123
   
   # Right
   OPENAI_API_KEY=sk-abc123
   ```

3. **Generate new key**:
   - Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
   - Create new secret key
   - Update `.env` file

4. **Restart application** after changing `.env`:
   ```bash
   # Kill running process and restart
   python main.py
   ```

---

### Issue: "RateLimitError"

**Symptoms:**
```python
openai.RateLimitError: Rate limit exceeded
```

**Solutions:**

1. **Wait and retry**:
   - Free tier has strict limits
   - Wait a few minutes before retrying

2. **Implement retry logic**:
   ```python
   import time
   from openai import RateLimitError
   
   for attempt in range(3):
       try:
           response = agent("Your question")
           break
       except RateLimitError:
           time.sleep(2 ** attempt)  # Exponential backoff
   ```

3. **Upgrade plan**:
   - Check [OpenAI Pricing](https://openai.com/pricing)
   - Upgrade to paid tier for higher limits

4. **Monitor usage**:
   - Check [Usage Dashboard](https://platform.openai.com/usage)
   - Set spending limits

---

### Issue: "eval() security warning"

**Symptoms:**
```python
Warning: eval() can execute arbitrary code
```

**Solutions:**

1. **Understand the risk**:
   - `calculate()` uses `eval()` for math
   - Only use with trusted input
   - Never use with user input directly

2. **Implement safe wrapper**:
   ```python
   import ast
   import operator
   
   def safe_calculate(expression):
       """Safer calculation using AST."""
       allowed_operators = {
           ast.Add: operator.add,
           ast.Sub: operator.sub,
           ast.Mult: operator.mul,
           ast.Div: operator.truediv,
           ast.Pow: operator.pow,
       }
       
       # Parse and evaluate safely
       # See full implementation in docs/examples.md
       pass
   ```

3. **Use alternative libraries**:
   ```bash
   pip install numexpr
   ```
   
   ```python
   import numexpr as ne
   result = ne.evaluate("2 * 3 + 4")
   ```

---

### Issue: "Maximum recursion depth exceeded"

**Symptoms:**
```python
RecursionError: maximum recursion depth exceeded
```

**Cause:** Agent stuck in infinite loop

**Solutions:**

1. **Limit iterations** in ReAct loop:
   ```python
   max_iterations = 10
   for i in range(max_iterations):
       result = agent(prompt)
       if "Answer:" in result:
           break
   ```

2. **Check prompt clarity**:
   - Ensure instructions are clear
   - Specify when to stop (Answer format)

3. **Reset agent**:
   ```python
   # Clear conversation history
   agent.messages = []
   if agent.system:
       agent.messages.append({"role": "system", "content": agent.system})
   ```

---

## API Issues

### Issue: "Connection timeout"

**Symptoms:**
```python
httpx.ConnectTimeout: Connection timeout
```

**Solutions:**

1. **Check internet connection**:
   ```bash
   ping openai.com
   ```

2. **Check proxy settings** (if behind corporate firewall):
   ```python
   # In config/settings.py
   import httpx
   
   client = OpenAI(
       api_key=os.getenv("OPENAI_API_KEY"),
       http_client=httpx.Client(
           proxies="http://proxy.example.com:8080"
       )
   )
   ```

3. **Increase timeout**:
   ```python
   client = OpenAI(
       api_key=os.getenv("OPENAI_API_KEY"),
       timeout=60.0  # Increase from default 30s
   )
   ```

---

### Issue: "Model not found"

**Symptoms:**
```python
openai.NotFoundError: The model 'gpt-4o' does not exist
```

**Solutions:**

1. **Check model access**:
   - Some models require paid account
   - Check [model availability](https://platform.openai.com/docs/models)

2. **Use available model**:
   ```python
   # Try fallback model
   from config import FALLBACK_MODEL
   agent = Agent(model=FALLBACK_MODEL)
   ```

3. **List available models**:
   ```python
   from config import client
   models = client.models.list()
   for model in models:
       print(model.id)
   ```

---

### Issue: "Token limit exceeded"

**Symptoms:**
```python
openai.BadRequestError: maximum context length exceeded
```

**Solutions:**

1. **Shorten conversation history**:
   ```python
   # Keep only recent messages
   max_messages = 10
   if len(agent.messages) > max_messages:
       system_msg = agent.messages[0]
       recent = agent.messages[-max_messages:]
       agent.messages = [system_msg] + recent
   ```

2. **Use smaller model**:
   ```python
   # gpt-3.5-turbo has 16k token limit
   agent = Agent(model="gpt-3.5-turbo")
   ```

3. **Reduce prompt size**:
   - Shorten system prompt
   - Summarize previous conversations

---

## Performance Issues

### Issue: "Slow response times"

**Solutions:**

1. **Use faster model**:
   ```python
   # gpt-3.5-turbo is faster than gpt-4o
   agent = Agent(model="gpt-3.5-turbo")
   ```

2. **Reduce temperature** (for faster, more consistent responses):
   ```python
   agent = Agent(temperature=0)
   ```

3. **Implement streaming** (for real-time output):
   ```python
   # Advanced: Use streaming API
   stream = client.chat.completions.create(
       model="gpt-4o",
       messages=agent.messages,
       stream=True
   )
   
   for chunk in stream:
       if chunk.choices[0].delta.content:
           print(chunk.choices[0].delta.content, end="")
   ```

4. **Cache responses** (for repeated queries):
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=100)
   def cached_query(question):
       return agent(question)
   ```

---

### Issue: "High API costs"

**Solutions:**

1. **Monitor usage**:
   - Check [Usage Dashboard](https://platform.openai.com/usage)
   - Set spending limits

2. **Optimize model choice**:
   - Use `gpt-3.5-turbo` for simple tasks
   - Reserve `gpt-4o` for complex reasoning

3. **Reduce token usage**:
   - Shorter system prompts
   - Clear conversation history periodically
   - Use fewer examples in prompts

4. **Implement caching**:
   - Cache common queries
   - Reuse results when possible

---

## Development Issues

### Issue: "Code formatter conflicts"

**Symptoms:**
```
Line too long (88 > 79 characters)
```

**Solutions:**

1. **Configure formatter**:
   ```bash
   # .flake8 or setup.cfg
   [flake8]
   max-line-length = 88
   ```

2. **Auto-format code**:
   ```bash
   pip install black
   black .
   ```

3. **Configure editor** (VS Code):
   ```json
   {
     "python.formatting.provider": "black",
     "editor.formatOnSave": true
   }
   ```

---

### Issue: "Import errors in IDE"

**Symptoms:**
- Red underlines in VS Code/PyCharm
- "Unresolved reference" warnings

**Solutions:**

1. **Select correct Python interpreter**:
   - VS Code: `Ctrl+Shift+P` → "Python: Select Interpreter" → Choose `./venv/`
   - PyCharm: File → Settings → Project → Python Interpreter

2. **Mark directories as source roots**:
   - PyCharm: Right-click folder → "Mark Directory as" → "Sources Root"

3. **Rebuild workspace**:
   - VS Code: `Ctrl+Shift+P` → "Developer: Reload Window"
   - PyCharm: File → Invalidate Caches → Restart

---

### Issue: "Tests not discovered"

**Symptoms:**
```bash
$ pytest
collected 0 items
```

**Solutions:**

1. **Check test file naming**:
   ```bash
   # Files should start with test_
   tests/test_tools.py  ✓
   tests/tools_test.py  ✗
   ```

2. **Check test function naming**:
   ```python
   # Functions should start with test_
   def test_calculate():  ✓
   def calculate_test():  ✗
   ```

3. **Ensure `__init__.py` in tests folder**:
   ```bash
   touch tests/__init__.py
   ```

4. **Run with discovery**:
   ```bash
   pytest --collect-only  # See what tests are found
   pytest -v              # Verbose output
   ```

---

## Getting More Help

### Debugging Steps

1. **Enable debug logging**:
   ```python
   import logging
   logging.basicConfig(level=logging.DEBUG)
   ```

2. **Check Python version**:
   ```bash
   python --version  # Should be 3.8+
   ```

3. **Check package versions**:
   ```bash
   pip list
   pip show openai
   ```

4. **Test OpenAI connection**:
   ```python
   from openai import OpenAI
   client = OpenAI()
   response = client.chat.completions.create(
       model="gpt-3.5-turbo",
       messages=[{"role": "user", "content": "test"}]
   )
   print(response.choices[0].message.content)
   ```

### Still Having Issues?

1. **Check existing issues** on GitHub
2. **Search documentation**:
   - [Getting Started](./getting-started.md)
   - [API Reference](./api-reference.md)
   - [Examples](./examples.md)
3. **Create new issue** with:
   - Error message
   - Steps to reproduce
   - Environment details
   - Code sample (if applicable)

---

## Common Error Messages Reference

| Error | Likely Cause | Quick Fix |
|-------|-------------|-----------|
| `No module named 'openai'` | Dependencies not installed | `pip install -r requirements.txt` |
| `AuthenticationError` | Wrong/missing API key | Check `.env` file |
| `RateLimitError` | Too many requests | Wait and retry |
| `NotFoundError` | Model doesn't exist | Use different model |
| `ModuleNotFoundError: config` | Wrong directory | Run from project root |
| `Connection timeout` | Network issue | Check internet/proxy |
| `Token limit exceeded` | Conversation too long | Clear message history |

---

**Still stuck?** Open an issue on GitHub with the tag `question` or `help-wanted`.
