# Deploy to nathanieldava.com

## Option 1: GitHub Pages (Free, recommended)
1. Create a GitHub account (if you don't have one): https://github.com
2. Create a new repository named `nathanieldava.github.io`
3. Upload all files from `d:\appcache` to the repository
4. Your site will be live at `https://nathanieldava.github.io`
5. To use a custom domain (`nathanieldava.com`):
   - Buy the domain from GoDaddy, Namecheap, or similar
   - Go to your GitHub repo Settings → Pages
   - Add your custom domain (`nathanieldava.com`) in the "Custom domain" field
   - Update your domain DNS settings (detailed instructions provided by GitHub)

## Option 2: Netlify (Free, very easy)
1. Go to https://app.netlify.com/signup
2. Sign up with GitHub / email
3. Drag & drop the `d:\appcache` folder into Netlify
4. Your site will be live instantly at a Netlify URL
5. To use `nathanieldava.com`:
   - Buy the domain
   - Go to your Netlify Site Settings → Domain Management
   - Add your custom domain and follow DNS setup

## Option 3: Your Own Server (VPS)
- Rent a VPS (DigitalOcean, Linode, AWS, etc.)
- Upload files via SSH/FTP
- Point DNS to your server's IP
- Use Nginx or Apache as the web server

## Local Testing
Run the Python server:
```powershell
cd d:\appcache
python server.py
# then open http://localhost:8000
```

Or use Python's built-in HTTP server (if Python 3+ installed):
```powershell
cd d:\appcache
python -m http.server 8000
# then open http://localhost:8000
```
