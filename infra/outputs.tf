output "website_url" {
  description = "La URL pública de tu dashboard"
  value       = aws_lb.alb.dns_name
}
