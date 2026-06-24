#!/usr/bin/env python3
import sys
import os
import hashlib
import urllib.parse

def decode_bencode(data, index=0):
    char = data[index:index+1]
    if not char:
        raise ValueError("Unexpected EOF")
    
    if char == b'i':
        end = data.find(b'e', index)
        if end == -1:
            raise ValueError("Unterminated integer")
        val = int(data[index+1:end])
        return val, end + 1
    elif char == b'l':
        items = []
        curr = index + 1
        while data[curr:curr+1] != b'e':
            val, next_curr = decode_bencode(data, curr)
            items.append(val)
            curr = next_curr
        return items, curr + 1
    elif char == b'd':
        res = {}
        curr = index + 1
        while data[curr:curr+1] != b'e':
            key, next_curr = decode_bencode(data, curr)
            val_start = next_curr
            val, next_curr = decode_bencode(data, val_start)
            if key == b'info':
                res['__info_raw__'] = data[val_start:next_curr]
            res[key] = val
            curr = next_curr
        return res, curr + 1
    elif char.isdigit():
        colon = data.find(b':', index)
        if colon == -1:
            raise ValueError("Unterminated string length")
        length = int(data[index:colon])
        start = colon + 1
        end = start + length
        if end > len(data):
            raise ValueError("String length exceeds data size")
        return data[start:end], end
    else:
        raise ValueError(f"Unknown bencode type: {char}")

def get_magnet_link(torrent_path):
    with open(torrent_path, 'rb') as f:
        data = f.read()
    
    decoded, _ = decode_bencode(data)
    if not isinstance(decoded, dict):
        raise ValueError("Invalid torrent file structure (not a dictionary)")
    
    if '__info_raw__' not in decoded:
        raise ValueError("Could not find 'info' dictionary in torrent file")
    
    info_bytes = decoded['__info_raw__']
    sha1 = hashlib.sha1(info_bytes).hexdigest()
    
    magnet = f"magnet:?xt=urn:btih:{sha1.upper()}"
    return magnet

def main():
    if len(sys.argv) < 2:
        print("Usage: torrent_to_magnet.py <path_to_torrent_file>")
        sys.exit(1)
        
    torrent_path = sys.argv[1]
    if not os.path.exists(torrent_path):
        print(f"Error: File not found: {torrent_path}")
        sys.exit(1)
        
    try:
        magnet = get_magnet_link(torrent_path)
        print(magnet)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
