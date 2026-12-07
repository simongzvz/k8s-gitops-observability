data "hcloud_ssh_keys" "all" {}

resource "hcloud_firewall" "k3s_fw" {
  name = "k3s-cluster-fw"

  rule {
    direction  = "in"
    protocol   = "tcp"
    port       = "22"
    source_ips = ["0.0.0.0/0", "::/0"]
  }

  rule {
    direction  = "in"
    protocol   = "tcp"
    port       = "80"
    source_ips = ["0.0.0.0/0", "::/0"]
  }

  rule {
    direction  = "in"
    protocol   = "tcp"
    port       = "443"
    source_ips = ["0.0.0.0/0", "::/0"]
  }

  rule {
    direction  = "in"
    protocol   = "tcp"
    port       = "6443"
    source_ips = ["0.0.0.0/0", "::/0"]
  }
}

resource "hcloud_server" "k3s_node" {
  name         = "k3s-master-01"
  image        = "ubuntu-24.04"
  server_type  = "cpx22"
  location     = "nbg1"
  ssh_keys     = data.hcloud_ssh_keys.all.ssh_keys[*].id
  firewall_ids = [hcloud_firewall.k3s_fw.id]

  user_data = <<-CLOUDINIT
    #cloud-config
    runcmd:
      - PUBLIC_IP=$(curl -s http://169.254.169.254/hetzner/v1/metadata/public-ipv4)
      - curl -sfL https://get.k3s.io | INSTALL_K3S_EXEC="server --tls-san $${PUBLIC_IP} --write-kubeconfig-mode 644" sh -
  CLOUDINIT
}

output "k3s_server_ip" {
  value = hcloud_server.k3s_node.ipv4_address
}
