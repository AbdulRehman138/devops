<?php
$requestUri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
$requestedPath = __DIR__ . $requestUri;

if ($requestUri !== '/' && file_exists($requestedPath) && !is_dir($requestedPath)) {
    return false;
}

if ($requestUri === '/api/status') {
    header('Content-Type: application/json');
    echo json_encode(['status' => 'ok', 'message' => 'PHP website is running']);
    return;
}

if ($requestUri === '/') {
    include __DIR__ . '/index.php';
    return;
}

http_response_code(404);
echo '<h1>404 Not Found</h1>';
