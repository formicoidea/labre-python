# Generated from Labre REST v1.
from .transport import LabreError, Transport

__all__ = ["LabreClient", "LabreError"]


class LabreClient(Transport):
    def search(self, params: dict | None = None):
        return self._request('GET', '/v1/search', None, params)

    def iter_search(self, params: dict | None = None):
        return self._paginate('GET', '/v1/search', None, params)

    def list_pages(self, params: dict | None = None):
        return self._request('GET', '/v1/pages', None, params)

    def iter_list_pages(self, params: dict | None = None):
        return self._paginate('GET', '/v1/pages', None, params)

    def trash_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/trash', id, params)

    def update_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id', id, params)

    def restore_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/restore', id, params)

    def move_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/move', id, params)

    def share_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/share', id, params)

    def publish_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/publish', id, params)

    def read_site(self, params: dict | None = None):
        return self._request('GET', '/v1/site', None, params)

    def create_page(self, params: dict | None = None):
        return self._request('POST', '/v1/pages', None, params)

    def read_page(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/pages/:id', id, params)

    def iter_read_page(self, id: str, params: dict | None = None):
        return self._paginate('GET', '/v1/pages/:id', id, params)

    def write_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/blocks', id, params)

    def read_canvas(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/canvases/:id', id, params)

    def write_canvas(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/canvases/:id/elements', id, params)

    def arrange_canvas(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/canvases/:id/arrange', id, params)

    def read_workshop(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/pages/:id/workshop', id, params)

    def add_embed(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/embeds', id, params)

    def query_base(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/query', id, params)

    def iter_query_base(self, id: str, params: dict | None = None):
        return self._paginate('POST', '/v1/bases/:id/query', id, params)

    def list_threads(self, params: dict | None = None):
        return self._request('GET', '/v1/threads', None, params)

    def iter_list_threads(self, params: dict | None = None):
        return self._paginate('GET', '/v1/threads', None, params)

    def read_thread(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/threads/:id/messages', id, params)

    def iter_read_thread(self, id: str, params: dict | None = None):
        return self._paginate('GET', '/v1/threads/:id/messages', id, params)

    def post_message(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/threads/:id/messages', id, params)

    def start_discussion(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/discussions', id, params)

    def resolve_thread(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/threads/:id/resolve', id, params)

    def edit_message(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/messages/:id', id, params)

    def delete_message(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/messages/:id/delete', id, params)

    def list_workspaces(self, params: dict | None = None):
        return self._request('GET', '/v1/workspaces', None, params)

    def read_workspace(self, params: dict | None = None):
        return self._request('GET', '/v1/workspace', None, params)

    def update_workspace(self, params: dict | None = None):
        return self._request('POST', '/v1/workspace', None, params)

    def set_workspace_property(self, params: dict | None = None):
        return self._request('POST', '/v1/workspace/properties', None, params)

    def list_library(self, params: dict | None = None):
        return self._request('GET', '/v1/library', None, params)

    def iter_list_library(self, params: dict | None = None):
        return self._paginate('GET', '/v1/library', None, params)

    def upload_to_library(self, params: dict | None = None):
        return self._request('POST', '/v1/library', None, params)

    def update_library_items(self, params: dict | None = None):
        return self._request('POST', '/v1/library/items', None, params)

    def duplicate_library_items(self, params: dict | None = None):
        return self._request('POST', '/v1/library/duplicate', None, params)

    def delete_library_items(self, params: dict | None = None):
        return self._request('POST', '/v1/library/delete', None, params)

    def replace_library_item(self, params: dict | None = None):
        return self._request('POST', '/v1/library/replace', None, params)

    def list_conversations(self, params: dict | None = None):
        return self._request('GET', '/v1/conversations', None, params)

    def iter_list_conversations(self, params: dict | None = None):
        return self._paginate('GET', '/v1/conversations', None, params)

    def start_conversation(self, params: dict | None = None):
        return self._request('POST', '/v1/conversations', None, params)

    def update_conversation(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/conversations/:id', id, params)

    def add_page_with_guests(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/conversations/:id/pages-with-guests', id, params)

    def list_notifications(self, params: dict | None = None):
        return self._request('GET', '/v1/notifications', None, params)

    def mark_notifications_read(self, params: dict | None = None):
        return self._request('POST', '/v1/notifications/read', None, params)

    def read_base(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/bases/:id', id, params)

    def create_base(self, params: dict | None = None):
        return self._request('POST', '/v1/bases', None, params)

    def add_base_rows(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/rows', id, params)

    def update_base_rows(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/rows/update', id, params)

    def set_base_property(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/properties', id, params)

    def set_base_view(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/views', id, params)

    def change_base_property_type(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/properties/type', id, params)

    def delete_base_rows(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/rows/delete', id, params)

    def update_base(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id', id, params)

    def list_sources(self, params: dict | None = None):
        return self._request('GET', '/v1/sources', None, params)

    def iter_list_sources(self, params: dict | None = None):
        return self._paginate('GET', '/v1/sources', None, params)

    def export(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/export/:id', id, params)

    def import_pages(self, params: dict | None = None):
        return self._request('POST', '/v1/imports', None, params)
