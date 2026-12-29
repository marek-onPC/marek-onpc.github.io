<script lang="ts">
  import { page } from '$app/stores';
  import { fetchClientDelete, fetchClientGet, fetchClientPatch } from '$lib/fetchClient';
  import { onMount } from 'svelte';
  import { isSafari, sessionToken } from '../../../../stores';
  import type { NoteWithContentType } from '../../../../types.js';
  import Loader from '../../../../components/Loader.svelte';
  import Modal from '../../../../components/Modal.svelte';
  import { goto } from '$app/navigation';
  import Checkbox from '../../../../components/Checkbox.svelte';
  import { switchPlaces } from '$lib/arrays';
  import { flip } from 'svelte/animate';

  // Prism
  import '../[id]/prism.css';
  import Prism from 'prismjs';
  import 'prismjs/components/prism-markup.js';
  import 'prismjs/components/prism-markdown.js';
  import 'prismjs/components/prism-python.js';
  import 'prismjs/components/prism-javascript.js';
  import 'prismjs/components/prism-jsx.js';
  import 'prismjs/components/prism-typescript.js';
  import 'prismjs/components/prism-tsx.js';
  import 'prismjs/components/prism-swift.js';
  import 'prismjs/components/prism-css.js';
  import 'prismjs/components/prism-scss.js';
  import 'prismjs/components/prism-go.js';
  import 'prismjs/components/prism-java.js';
  import 'prism-svelte';

  const noteId = $page.params.id;
  let isOpenedDeleteModal: boolean = false;
  let isDeleted: boolean = false;
  let initNoteData: NoteWithContentType;
  let updatedNoteData: NoteWithContentType;

  const getCodeLanguage = () => {
    const language = updatedNoteData.language;
    return language && Prism.languages[language] ? language : 'markup';
  };

  const loadNote = async () => {
    try {
      const note = await fetchClientGet(`/notes/${noteId}`, $sessionToken.accessToken);
      initNoteData = note.data as NoteWithContentType;
      updatedNoteData = structuredClone(initNoteData);
    } catch (e) {
      console.log(e);
    }
  };

  const updateNote = async () => {
    try {
      await fetchClientPatch(`/notes/${noteId}`, $sessionToken.accessToken, {
        title: updatedNoteData.title,
        language: updatedNoteData.language,
        is_published: updatedNoteData.is_published,
        cards: updatedNoteData.cards
      });
      initNoteData = structuredClone(updatedNoteData);
    } catch (e) {
      console.log(e);
    }
  };

  const deleteNote = async () => {
    try {
      await fetchClientDelete(`/notes/${noteId}`, $sessionToken.accessToken);
      isDeleted = true;
      isOpenedDeleteModal = false;
      goto('/dashboard');
    } catch (e) {
      console.log(e);
    }
  };

  const addNoteCard = async () => {
    !updatedNoteData.cards
      ? (updatedNoteData.cards = [{ subtitle: '', content: '' }])
      : (updatedNoteData.cards = [...updatedNoteData.cards, { subtitle: '', content: '' }]);
  };

  const removeNoteCard = async (indexToRemove: number) => {
    if (updatedNoteData.cards) {
      const afterRemoval = updatedNoteData.cards.filter((_, index) => {
        return index !== indexToRemove;
      });

      updatedNoteData.cards = [...afterRemoval];

      const focusedElement = document.activeElement as HTMLElement | null;
      if (focusedElement) {
        focusedElement.blur();
      }
    }
  };

  const syncCodeScroll = (event: Event) => {
    const textarea = event.currentTarget;
    const highlightedCode = textarea instanceof HTMLTextAreaElement
      ? textarea.previousElementSibling
      : null;

    if (textarea instanceof HTMLTextAreaElement && highlightedCode instanceof HTMLElement) {
      highlightedCode.scrollTop = textarea.scrollTop;
      highlightedCode.scrollLeft = textarea.scrollLeft;
    }
  };

  onMount(() => {
    loadNote();
  });
</script>

<div class="update__page">
  {#if isOpenedDeleteModal}
    <Modal
      bind:isOpened={isOpenedDeleteModal}
      text={`Would you like to delete ${updatedNoteData.title} note?`}
      callback={deleteNote}
    />
  {/if}
  {#if initNoteData && !isDeleted}
    <div class="update__header">
      <div class="update__title-wrapper">
        <input name="title" type="text" class="update__title" bind:value={updatedNoteData.title} />
        <label for="title">title</label>
      </div>
      <div class="update__language-wrapper">
        <input
          name="language"
          type="text"
          class="update__language"
          bind:value={updatedNoteData.language}
        />
        <label for="language">language</label>
      </div>
      <Checkbox title="Publish" bind:isChecked={updatedNoteData.is_published} />
      <button
        class={`button update__delete ${$isSafari ? '--safari' : ''}`}
        on:click={() => (isOpenedDeleteModal = true)}>♻</button
      >
    </div>
    {#if updatedNoteData.cards}
      {#each updatedNoteData.cards as card, index (card)}
        <div class="update__edit-card-wrapper" animate:flip={{ duration: 250 }}>
          <input
            class="update__edit-card-title"
            name={`${updatedNoteData.id}_${index}_title`}
            id={`${updatedNoteData.id}_${index}_title`}
            bind:value={card.subtitle}
          />
          <label for={`${updatedNoteData.id}_${index}_title`}>subtitle</label>
          <button
            class={`update__remove-card ${$isSafari ? '--safari' : ''}`}
            on:click={() => removeNoteCard(index)}>♻</button
          >
          <div class="update__edit-card-divider"></div>
          <div class="update__edit-card-editor">
            <pre class={`language-${getCodeLanguage()}`} aria-hidden="true"><code
                class={`language-${getCodeLanguage()}`}
                >{@html Prism.highlight(
                  card.content,
                  Prism.languages[getCodeLanguage()],
                  getCodeLanguage()
                )}</code
              ></pre>
            <textarea
              class="update__edit-card-content"
              name={`${updatedNoteData.id}_${index}`}
              id={`${updatedNoteData.id}_${index}`}
              bind:value={card.content}
              spellcheck="false"
              on:scroll={syncCodeScroll}
            />
          </div>

          <label class="update__edit-card-label" for={`${updatedNoteData.id}_${index}`}
            >note content</label
          >
          {#if updatedNoteData.cards}
            {#if index > 0}
              <button
                class="update__move-up-card arrow-up"
                on:click={() =>
                  (updatedNoteData.cards = switchPlaces(
                    updatedNoteData.cards || [],
                    index,
                    index - 1
                  ))}>▲</button
              >
            {/if}

            {#if index < updatedNoteData.cards.length - 1}
              <button
                class="update__move-down-card"
                on:click={() =>
                  (updatedNoteData.cards = switchPlaces(
                    updatedNoteData.cards || [],
                    index,
                    index + 1
                  ))}>▼</button
              >
            {/if}
          {/if}
        </div>
      {/each}
    {/if}

    <button class="button update__add" on:click={addNoteCard}>+</button>
    {#if JSON.stringify(initNoteData) !== JSON.stringify(updatedNoteData)}
      <button class="button update__save" on:click={updateNote}>Save</button>
    {/if}
  {:else}
    <Loader />
  {/if}
</div>

<style lang="scss">
  .update {
    &__page {
      display: flex;
      flex-direction: column;
      width: auto;
    }

    &__header {
      display: flex;
      width: auto;
    }

    &__title,
    &__language {
      width: 100%;
      font-size: 18px;
      font-weight: 600;
      text-align: center;
      padding: 25px 10px 10px 10px;
      margin: 0px 10px 35px 0px;
      border: none;
      border-radius: 5px;
      border: 2px solid #fff;
      transition: 0.25s ease-in-out;

      &:focus {
        outline: none;
        border: 2px solid #42b883;
      }
    }

    &__language {
      margin: 0px 10px 35px 10px;
      width: 100px !important;
    }

    &__title-wrapper {
      width: 100% !important;
    }

    &__delete {
      color: #fff;
      background-color: rgb(165, 2, 2);
      height: 60px !important;
      width: 65px;
      font-weight: 800;
      font-size: 24px;
      line-height: 22px;
      transition: 0.25s ease-in-out;
      cursor: pointer;
      border-width: 0px;
      border-radius: 5px;
      margin-left: 15px;

      &:hover {
        background-color: rgb(107, 9, 9);
      }

      &.--safari {
        font-size: 40px;
        padding-top: 2px;
      }
    }

    &__edit-card-title {
      font-weight: 600;
      text-align: center;
      padding: 25px 35px 10px 35px;
      border-radius: 5px;
      border: 2px solid #fff;
      transition: 0.25s ease-in-out;
      border-bottom-left-radius: 0;
      border-bottom-right-radius: 0;
    }

    &__edit-card-divider {
      height: 32px;
      background-color: #fff;
      transition: 0.25s ease-in-out;
      border: 2px solid #fff;
      border-bottom: none;
      margin: -1px 0px -1px 0px;
    }

    &__edit-card-editor {
      position: relative;
      min-height: 75px;
      border: 2px solid #fff;
      border-top: none;
      border-radius: 0 0 5px 5px;
      transition: 0.25s ease-in-out;

      pre {
        width: 100%;
        height: auto;
        min-height: 75px;
        max-height: 350px;
        box-sizing: border-box;
        margin: 0;
      }
    }

    &__edit-card-content {
      position: absolute;
      inset: 0;
      box-sizing: border-box;
      width: 100%;
      margin: 0;
      padding: 1em;
      border: 0;
      border-radius: inherit;
      outline: none;
      background: transparent;
      color: transparent;
      -webkit-text-fill-color: transparent;
      caret-color: #ccc;
      resize: none;
      overflow: auto;
      scrollbar-width: thin;
      font-family: Consolas, Monaco, 'Andale Mono', 'Ubuntu Mono', monospace;
      font-size: 12px;
      font-weight: normal;
      line-height: 1.5;
      text-align: left;
      white-space: pre;
      word-spacing: normal;
      word-break: normal;
      overflow-wrap: normal;
      tab-size: 4;
    }

    &__edit-card-label {
      top: 60px !important;
      left: 7.5px !important;
    }

    &__remove-card {
      position: absolute;
      top: 0;
      left: 0;
      color: #fff;
      background-color: rgb(165, 2, 2);
      height: 32px !important;
      width: 24px;
      font-size: 14px;
      font-weight: 800;
      line-height: 22px;
      padding: 0px 0px 0px 0px;
      border-top-left-radius: 5px;
      border-bottom-right-radius: 5px;
      transition: 0.25s ease-in-out;
      cursor: pointer;
      border-width: 0px;

      &.--safari {
        font-size: 24px;
        padding: 0px 0px 5px 0px;
      }
    }

    &__move-up-card,
    &__move-down-card {
      position: absolute;
      top: 0;
      right: 0;
      color: #fff;
      background-color: #42b883;
      height: 23px !important;
      width: 23px;
      font-weight: 800;
      line-height: 22px;
      padding: 0px 5px;
      transition: 0.25s ease-in-out;
      cursor: pointer;
      border-width: 0px;
    }

    &__move-up-card {
      &.arrow-up {
        border-top-right-radius: 5px;
      }
    }

    &__move-down-card {
      top: 28px;
    }

    &__title-wrapper,
    &__edit-card-wrapper,
    &__language-wrapper {
      display: flex;
      width: auto;
      position: relative;

      label {
        position: absolute;
        top: 2.5px;
        left: 7.5px;
        font-size: 16px;
        color: #35495e;
        transition: 0.25s ease-in-out;
        opacity: 0.5;
      }

      &:focus-within {
        label {
          top: 0px;
          left: 5px;
          font-size: 12px;
          color: #42b883;
          opacity: 1;
        }
      }
    }

    &__language-wrapper {
      label {
        left: 17.5px;
      }

      &:focus-within {
        label {
          left: 15px;
        }
      }
    }

    &__edit-card-wrapper {
      flex-direction: column;

      label {
        top: 5px;
        left: 29px;
      }

      &:focus-within {
        label {
          top: 3.5px;
          left: 23px;
        }

        .update__edit-card-label {
          top: 50px !important;
          left: 5px !important;
        }

        .update__remove-card {
          top: 2px;
          left: 2px;
          height: 16px !important;
          width: 18px;
          font-weight: 800;
          line-height: 16px;
          font-size: 12px;
          border-top-left-radius: 3px;
          border-bottom-right-radius: 3px;
        }

        .update__edit-card-title {
          padding: 20px 35px 10px 10px;
          outline: none;
          border: 2px solid #42b883;
        }

        .update__edit-card-title {
          border-bottom: 1px solid #42b883;
        }

        .update__edit-card-divider {
          height: 20px;
          border: 2px solid #42b883;
          border-top: 2px solid #42b883;
          border-bottom: none;
        }

        .update__edit-card-editor {
          border-color: #42b883;

          pre {
            min-height: 300px;
          }
        }

        .update__move-down-card {
          top: 23px;
        }
      }
    }

    &__add {
      width: 50px;
      margin: 25px auto;
    }

    &__save {
      margin: 25px auto;
    }
  }
</style>
