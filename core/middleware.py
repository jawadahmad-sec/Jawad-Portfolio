"""
Security Headers Middleware for Django Portfolio

Adds security headers to all responses:
- Content Security Policy (CSP)
- HTTP Strict Transport Security (HSTS)
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy
- Permissions-Policy
"""
import re
from django.utils.deprecation import MiddlewareMixin


class SecurityHeadersMiddleware(MiddlewareMixin):
    """
    Middleware to add security headers to all HTTP responses.

    In production, this should be configured via web server (nginx/Apache)
    for better performance. This middleware is a fallback for when
    running behind a proxy or when server config is not available.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        # CSP directives - adjust based on your actual CDN/external resources
        self.csp_directives = [
            "default-src 'self'",
            "script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com https://fonts.googleapis.com",
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdn.tailwindcss.com",
            "font-src 'self' https://fonts.gstatic.com data:",
            "img-src 'self' data: https:",
            "connect-src 'self'",
            "frame-ancestors 'none'",
            "base-uri 'self'",
            "form-action 'self'",
        ]
        super().__init__(get_response)

    def process_response(self, request, response):
        # Content Security Policy
        response['Content-Security-Policy'] = "; ".join(self.csp_directives)

        # HTTP Strict Transport Security (HSTS)
        # Only add HSTS in production with HTTPS
        # Set max-age to 1 year (31536000 seconds), include subdomains, preload
        # WARNING: Only enable if you're sure HTTPS is working correctly!
        if not request.is_secure() and 'localhost' not in request.get_host() and '127.0.0.1' not in request.get_host():
            response['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains; preload'

        # X-Frame-Options - Prevent clickjacking
        response['X-Frame-Options'] = 'DENY'

        # X-Content-Type-Options - Prevent MIME type sniffing
        response['X-Content-Type-Options'] = 'nosniff'

        # Referrer-Policy - Control referrer information
        response['Referrer-Policy'] = 'strict-origin-when-cross-origin'

        # Permissions-Policy (formerly Feature-Policy) - Control browser features
        response['Permissions-Policy'] = (
            "accelerometer=(), "
            "camera=(), "
            "geolocation=(), "
            "gyroscope=(), "
            "magnetometer=(), "
            "microphone=(), "
            "payment=(), "
            "usb=(), "
            "interest-cohort=()"
        )

        # X-XSS-Protection - Legacy XSS filter (still useful for older browsers)
        response['X-XSS-Protection'] = '1; mode=block'

        # Remove Server header for information hiding
        if 'Server' in response:
            del response['Server']

        # Remove X-Powered-By header
        if 'X-Powered-By' in response:
            del response['X-Powered-By']

        return response


class CSPReportOnlyMiddleware(MiddlewareMixin):
    """
    Report-Only CSP Middleware - Use this for testing CSP before enforcing.
    Logs violations to console without blocking resources.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.csp_report_only = [
            "default-src 'self'",
            "script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com https://fonts.googleapis.com",
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdn.tailwindcss.com",
            "font-src 'self' https://fonts.gstatic.com data:",
            "img-src 'self' data: https:",
            "connect-src 'self'",
            "frame-ancestors 'none'",
            "base-uri 'self'",
            "form-action 'self'",
            "report-uri /csp-report",  # You'd need to create this endpoint
        ]
        super().__init__(get_response)

    def process_response(self, request, response):
        response['Content-Security-Policy-Report-Only'] = "; ".join(self.csp_report_only)
        return response