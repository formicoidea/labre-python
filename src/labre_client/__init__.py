# Generated from Labre REST v1.
from .transport import LabreError, Transport

__all__ = ["LabreClient", "LabreError"]


class LabreClient(Transport):
    def list_workspaces(self, params: dict | None = None):
        return self._request('GET', '/v1/workspaces', [], params)

    def iter_list_workspaces(self, params: dict | None = None):
        return self._paginate('GET', '/v1/workspaces', [], params)

    def list_workspace_users(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/workspaces/:id/users', [id], params)

    def iter_list_workspace_users(self, id: str, params: dict | None = None):
        return self._paginate('GET', '/v1/workspaces/:id/users', [id], params)

    def get_workspace_user(self, id: str, user_id: str, params: dict | None = None):
        return self._request('GET', '/v1/workspaces/:id/users/:userId', [id, user_id], params)

    def read_workspace(self, params: dict | None = None):
        return self._request('GET', '/v1/workspace', [], params)

    def update_workspace(self, params: dict | None = None):
        return self._request('POST', '/v1/workspace', [], params)

    def set_workspace_property(self, params: dict | None = None):
        return self._request('POST', '/v1/workspace/properties', [], params)

    def list_featured(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/pages/:id/featured', [id], params)

    def feature_blocks(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/featured', [id], params)

    def resolve_reference(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/references/resolve', [id], params)

    def search(self, params: dict | None = None):
        return self._request('GET', '/v1/search', [], params)

    def iter_search(self, params: dict | None = None):
        return self._paginate('GET', '/v1/search', [], params)

    def list_pages(self, params: dict | None = None):
        return self._request('GET', '/v1/pages', [], params)

    def iter_list_pages(self, params: dict | None = None):
        return self._paginate('GET', '/v1/pages', [], params)

    def create_page(self, params: dict | None = None):
        return self._request('POST', '/v1/pages', [], params)

    def read_dashboard(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/dashboards/:id', [id], params)

    def create_dashboard(self, params: dict | None = None):
        return self._request('POST', '/v1/dashboards', [], params)

    def read_page(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/pages/:id', [id], params)

    def iter_read_page(self, id: str, params: dict | None = None):
        return self._paginate('GET', '/v1/pages/:id', [id], params)

    def update_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id', [id], params)

    def list_blocks(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/pages/:id/blocks', [id], params)

    def iter_list_blocks(self, id: str, params: dict | None = None):
        return self._paginate('GET', '/v1/pages/:id/blocks', [id], params)

    def write_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/blocks', [id], params)

    def read_block(self, id: str, block_id: str, params: dict | None = None):
        return self._request('GET', '/v1/pages/:id/blocks/:blockId', [id, block_id], params)

    def remove_featured_blocks(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/featured/remove', [id], params)

    def add_embed(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/embeds', [id], params)

    def move_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/move', [id], params)

    def trash_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/trash', [id], params)

    def restore_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/restore', [id], params)

    def share_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/share', [id], params)

    def read_site(self, params: dict | None = None):
        return self._request('GET', '/v1/site', [], params)

    def publish_page(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/publish', [id], params)

    def import_pages(self, params: dict | None = None):
        return self._request('POST', '/v1/imports', [], params)

    def export(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/export/:id', [id], params)

    def list_source_readings(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/sources/:id/readings/periods', [id], params)

    def read_source_reading(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/sources/:id/readings/rows', [id], params)

    def compare_source_readings(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/sources/:id/readings/compare', [id], params)

    def configure_source_readings(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/readings/configure', [id], params)

    def add_source_reading_row(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/readings/add-row', [id], params)

    def set_source_reading_value(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/readings/value', [id], params)

    def track_source_reading_property(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/readings/track', [id], params)

    def set_source_readings_enabled(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/readings/enabled', [id], params)

    def set_source_reading_step(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/readings/step', [id], params)

    def list_sources(self, params: dict | None = None):
        return self._request('GET', '/v1/sources', [], params)

    def iter_list_sources(self, params: dict | None = None):
        return self._paginate('GET', '/v1/sources', [], params)

    def read_source(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/sources/:id', [id], params)

    def query_source(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/query', [id], params)

    def iter_query_source(self, id: str, params: dict | None = None):
        return self._paginate('POST', '/v1/sources/:id/query', [id], params)

    def describe_source_readings(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/sources/:id/readings', [id], params)

    def create_source_reading(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/sources/:id/readings', [id], params)

    def calculate_base_view(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/calculate', [id], params)

    def read_base_chart(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/chart', [id], params)

    def read_base_feed(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/feed', [id], params)

    def iter_read_base_feed(self, id: str, params: dict | None = None):
        return self._paginate('POST', '/v1/bases/:id/feed', [id], params)

    def read_base(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/bases/:id', [id], params)

    def update_base(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id', [id], params)

    def create_base(self, params: dict | None = None):
        return self._request('POST', '/v1/bases', [], params)

    def query_base(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/query', [id], params)

    def iter_query_base(self, id: str, params: dict | None = None):
        return self._paginate('POST', '/v1/bases/:id/query', [id], params)

    def add_base_rows(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/rows', [id], params)

    def update_base_rows(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/rows/update', [id], params)

    def delete_base_rows(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/rows/delete', [id], params)

    def set_base_property(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/properties', [id], params)

    def change_base_property_type(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/properties/type', [id], params)

    def set_base_view(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/bases/:id/views', [id], params)

    def feature_frame(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/canvases/:id/featured', [id], params)

    def remove_featured_frame(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/canvases/:id/featured/remove', [id], params)

    def read_canvas(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/canvases/:id', [id], params)

    def write_canvas(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/canvases/:id/elements', [id], params)

    def arrange_canvas(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/canvases/:id/arrange', [id], params)

    def read_workshop(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/pages/:id/workshop', [id], params)

    def list_library(self, params: dict | None = None):
        return self._request('GET', '/v1/library', [], params)

    def iter_list_library(self, params: dict | None = None):
        return self._paginate('GET', '/v1/library', [], params)

    def upload_to_library(self, params: dict | None = None):
        return self._request('POST', '/v1/library', [], params)

    def update_library_items(self, params: dict | None = None):
        return self._request('POST', '/v1/library/items', [], params)

    def duplicate_library_items(self, params: dict | None = None):
        return self._request('POST', '/v1/library/duplicate', [], params)

    def replace_library_item(self, params: dict | None = None):
        return self._request('POST', '/v1/library/replace', [], params)

    def delete_library_items(self, params: dict | None = None):
        return self._request('POST', '/v1/library/delete', [], params)

    def list_threads(self, params: dict | None = None):
        return self._request('GET', '/v1/threads', [], params)

    def iter_list_threads(self, params: dict | None = None):
        return self._paginate('GET', '/v1/threads', [], params)

    def read_thread(self, id: str, params: dict | None = None):
        return self._request('GET', '/v1/threads/:id/messages', [id], params)

    def iter_read_thread(self, id: str, params: dict | None = None):
        return self._paginate('GET', '/v1/threads/:id/messages', [id], params)

    def post_message(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/threads/:id/messages', [id], params)

    def start_discussion(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/pages/:id/discussions', [id], params)

    def resolve_thread(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/threads/:id/resolve', [id], params)

    def edit_message(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/messages/:id', [id], params)

    def delete_message(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/messages/:id/delete', [id], params)

    def list_conversations(self, params: dict | None = None):
        return self._request('GET', '/v1/conversations', [], params)

    def iter_list_conversations(self, params: dict | None = None):
        return self._paginate('GET', '/v1/conversations', [], params)

    def start_conversation(self, params: dict | None = None):
        return self._request('POST', '/v1/conversations', [], params)

    def update_conversation(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/conversations/:id', [id], params)

    def add_page_with_guests(self, id: str, params: dict | None = None):
        return self._request('POST', '/v1/conversations/:id/pages-with-guests', [id], params)

    def list_notifications(self, params: dict | None = None):
        return self._request('GET', '/v1/notifications', [], params)

    def iter_list_notifications(self, params: dict | None = None):
        return self._paginate('GET', '/v1/notifications', [], params)

    def mark_notifications_read(self, params: dict | None = None):
        return self._request('POST', '/v1/notifications/read', [], params)
