<script lang="ts">
  import { fetchClientGet } from '$lib/fetchClient';
  import { onMount } from 'svelte';
  import type { NoteWithContentType } from '../../types';
  import { sessionToken } from '../../stores';
  import Card from '../../components/Card.svelte';
  import Loader from '../../components/Loader.svelte';

  let notesData: Array<NoteWithContentType>;

  const loadNotes = async () => {
    try {
      const raw = await fetchClientGet('/notes', $sessionToken.accessToken, {
        is_published__list: [true, false]
      });
      notesData = raw.data as Array<NoteWithContentType>;
    } catch (e) {
      console.log(e);
    }
  };

  onMount(() => {
    loadNotes();
  });
</script>

<div class="dashboard-list">
  {#if notesData}
    {#each notesData as card}
      <a href={`/dashboard/edit-notes/${card.id}`}><Card noteData={card} showShowStatus={true} /></a
      >
    {/each}
  {:else}
    <Loader />
  {/if}
</div>

<style lang="scss">
  .dashboard-list {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;

    a {
      text-decoration: inherit;
      color: inherit;
      cursor: auto;
      width: 100%;
      max-width: 300px;
    }
  }
</style>
