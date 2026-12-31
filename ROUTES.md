# REST v1

Pass path identifiers in URL order (e.g. id, blockId), then an optional object/dict. Use the exact query keys below or JSON for POST. A star marks methods with an iterator (e.g. iterListPages / iter_list_pages).

| JavaScript | Python | HTTP | Query keys or body |
| --- | --- | --- | --- |
| listWorkspaces | list_workspaces | GET /v1/workspaces | limit, cursor ★ |
| listWorkspaceUsers | list_workspace_users | GET /v1/workspaces/:id/users | limit, cursor ★ |
| getWorkspaceUser | get_workspace_user | GET /v1/workspaces/:id/users/:userId |  |
| readWorkspace | read_workspace | GET /v1/workspace | workspaceId |
| updateWorkspace | update_workspace | POST /v1/workspace | JSON |
| setWorkspaceProperty | set_workspace_property | POST /v1/workspace/properties | JSON |
| listFeatured | list_featured | GET /v1/pages/:id/featured |  |
| featureBlocks | feature_blocks | POST /v1/pages/:id/featured | JSON |
| resolveReference | resolve_reference | POST /v1/pages/:id/references/resolve | JSON |
| search | search | GET /v1/search | q, limit, cursor, within, workspace_id, title_only, created_from, created_to, updated_from, updated_to ★ |
| listPages | list_pages | GET /v1/pages | limit, cursor, trash, archived, shared, templates, workspace_id ★ |
| createPage | create_page | POST /v1/pages | JSON |
| readDashboard | read_dashboard | GET /v1/dashboards/:id |  |
| createDashboard | create_dashboard | POST /v1/dashboards | JSON |
| readPage | read_page | GET /v1/pages/:id | cursor ★ |
| updatePage | update_page | POST /v1/pages/:id | JSON |
| listBlocks | list_blocks | GET /v1/pages/:id/blocks | limit, cursor ★ |
| writePage | write_page | POST /v1/pages/:id/blocks | JSON |
| readBlock | read_block | GET /v1/pages/:id/blocks/:blockId |  |
| removeFeaturedBlocks | remove_featured_blocks | POST /v1/pages/:id/featured/remove | JSON |
| addEmbed | add_embed | POST /v1/pages/:id/embeds | JSON |
| movePage | move_page | POST /v1/pages/:id/move | JSON |
| trashPage | trash_page | POST /v1/pages/:id/trash | JSON |
| restorePage | restore_page | POST /v1/pages/:id/restore | JSON |
| sharePage | share_page | POST /v1/pages/:id/share | JSON |
| readSite | read_site | GET /v1/site | workspaceId |
| publishPage | publish_page | POST /v1/pages/:id/publish | JSON |
| importPages | import_pages | POST /v1/imports | JSON |
| export | export | GET /v1/export/:id | format, view, source |
| listSourceReadings | list_source_readings | GET /v1/sources/:id/readings/periods | base_id, after, limit |
| readSourceReading | read_source_reading | GET /v1/sources/:id/readings/rows | base_id, period_id, after, limit |
| compareSourceReadings | compare_source_readings | GET /v1/sources/:id/readings/compare | base_id, from_id, to_id, property_id, after, limit |
| configureSourceReadings | configure_source_readings | POST /v1/sources/:id/readings/configure | JSON |
| addSourceReadingRow | add_source_reading_row | POST /v1/sources/:id/readings/add-row | JSON |
| setSourceReadingValue | set_source_reading_value | POST /v1/sources/:id/readings/value | JSON |
| trackSourceReadingProperty | track_source_reading_property | POST /v1/sources/:id/readings/track | JSON |
| setSourceReadingsEnabled | set_source_readings_enabled | POST /v1/sources/:id/readings/enabled | JSON |
| setSourceReadingStep | set_source_reading_step | POST /v1/sources/:id/readings/step | JSON |
| listSources | list_sources | GET /v1/sources | workspaceId, limit, cursor ★ |
| readSource | read_source | GET /v1/sources/:id | base_id |
| querySource | query_source | POST /v1/sources/:id/query | JSON ★ |
| describeSourceReadings | describe_source_readings | GET /v1/sources/:id/readings | base_id |
| createSourceReading | create_source_reading | POST /v1/sources/:id/readings | JSON |
| calculateBaseView | calculate_base_view | POST /v1/bases/:id/calculate | JSON |
| readBaseChart | read_base_chart | POST /v1/bases/:id/chart | JSON |
| readBaseFeed | read_base_feed | POST /v1/bases/:id/feed | JSON ★ |
| readBase | read_base | GET /v1/bases/:id |  |
| updateBase | update_base | POST /v1/bases/:id | JSON |
| createBase | create_base | POST /v1/bases | JSON |
| queryBase | query_base | POST /v1/bases/:id/query | JSON ★ |
| addBaseRows | add_base_rows | POST /v1/bases/:id/rows | JSON |
| updateBaseRows | update_base_rows | POST /v1/bases/:id/rows/update | JSON |
| deleteBaseRows | delete_base_rows | POST /v1/bases/:id/rows/delete | JSON |
| setBaseProperty | set_base_property | POST /v1/bases/:id/properties | JSON |
| changeBasePropertyType | change_base_property_type | POST /v1/bases/:id/properties/type | JSON |
| setBaseView | set_base_view | POST /v1/bases/:id/views | JSON |
| featureFrame | feature_frame | POST /v1/canvases/:id/featured | JSON |
| removeFeaturedFrame | remove_featured_frame | POST /v1/canvases/:id/featured/remove | JSON |
| readCanvas | read_canvas | GET /v1/canvases/:id | marks, frame_id, export, xmi, audit, templates |
| writeCanvas | write_canvas | POST /v1/canvases/:id/elements | JSON |
| arrangeCanvas | arrange_canvas | POST /v1/canvases/:id/arrange | JSON |
| readWorkshop | read_workshop | GET /v1/pages/:id/workshop |  |
| listLibrary | list_library | GET /v1/library | workspaceId, section, q, tag, limit, cursor ★ |
| uploadToLibrary | upload_to_library | POST /v1/library | JSON |
| updateLibraryItems | update_library_items | POST /v1/library/items | JSON |
| duplicateLibraryItems | duplicate_library_items | POST /v1/library/duplicate | JSON |
| replaceLibraryItem | replace_library_item | POST /v1/library/replace | JSON |
| deleteLibraryItems | delete_library_items | POST /v1/library/delete | JSON |
| listThreads | list_threads | GET /v1/threads | page_id, limit, cursor ★ |
| readThread | read_thread | GET /v1/threads/:id/messages | limit, cursor ★ |
| postMessage | post_message | POST /v1/threads/:id/messages | JSON |
| startDiscussion | start_discussion | POST /v1/pages/:id/discussions | JSON |
| resolveThread | resolve_thread | POST /v1/threads/:id/resolve | JSON |
| editMessage | edit_message | POST /v1/messages/:id | JSON |
| deleteMessage | delete_message | POST /v1/messages/:id/delete | JSON |
| listConversations | list_conversations | GET /v1/conversations | limit, cursor, q ★ |
| startConversation | start_conversation | POST /v1/conversations | JSON |
| updateConversation | update_conversation | POST /v1/conversations/:id | JSON |
| addPageWithGuests | add_page_with_guests | POST /v1/conversations/:id/pages-with-guests | JSON |
| listNotifications | list_notifications | GET /v1/notifications | limit, cursor, unread_only ★ |
| markNotificationsRead | mark_notifications_read | POST /v1/notifications/read | JSON |
