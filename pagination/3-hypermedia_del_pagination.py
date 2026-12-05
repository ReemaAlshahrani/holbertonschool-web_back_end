#!/usr/bin/env python3
"""
Deletion-resilient hypermedia pagination
"""

import csv
import math
from typing import Dict, List


class Server:
    """Server class to paginate a database of popular baby names.
    """
    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self):
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Cached dataset
        """
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Dataset indexed by sorting position, starting at 0
        """
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            truncated_dataset = dataset[:1000]
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None, page_size: int = 10) -> Dict:
        """Return a deletion-resilient hypermedia pagination dictionary.
        """
        indexed_data = self.indexed_dataset()
        max_key = max(indexed_data.keys()) if indexed_data else -1

        if index is None:
            index = 0

        assert isinstance(index, int) and 0 <= index <= max_key
        assert isinstance(page_size, int) and page_size > 0

        data: List[List] = []
        current_idx = index
        collected = 0

        while collected < page_size and current_idx <= max_key:
            if current_idx in indexed_data:
                data.append(indexed_data[current_idx])
                collected += 1
            current_idx += 1

        next_index = current_idx if current_idx <= max_key else None

        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": next_index,
        }
