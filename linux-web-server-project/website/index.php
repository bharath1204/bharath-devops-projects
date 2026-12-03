
<?php
$server_name = $_SERVER['SERVER_NAME'];
$php_version = phpversion();
$server_time = date("d-m-Y H:i:s");
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Linux Web Server Project</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

<div class="container">
    <h1>Linux Web Server Hosting</h1>
    <p class="subtitle">Powered by Nginx, PHP and Ubuntu Linux</p>

    <div class="card">
        <h2>Server Information</h2>
        <p><strong>Web Server:</strong> Nginx</p>
        <p><strong>PHP Version:</strong> <?php echo $php_version; ?></p>
        <p><strong>Server Name:</strong> <?php echo htmlspecialchars($server_name); ?></p>
        <p><strong>Server Time:</strong> <?php echo $server_time; ?></p>
        <p><strong>Status:</strong> Online</p>
    </div>

    <a href="about.php" class="button">About This Project</a>
</div>

</body>
</html>
