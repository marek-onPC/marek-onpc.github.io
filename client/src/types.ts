import type { IconDefinition } from '@fortawesome/free-brands-svg-icons';

// Camel case to snake_case conversion
export type CamelToSnakeKeys<KeyToConvert extends string | number | symbol> =
  KeyToConvert extends `${infer FirstPartOfKey}${infer SecondPartOfKey}`
    ? `${FirstPartOfKey extends Capitalize<FirstPartOfKey> ? '_' : ''}${Lowercase<FirstPartOfKey>}${CamelToSnakeKeys<SecondPartOfKey>}`
    : KeyToConvert;

export type CamelCaseObjectToDeepSnake<CamelCaseObject> = {
  [ObjectsKey in keyof CamelCaseObject as CamelToSnakeKeys<ObjectsKey>]: CamelCaseObjectToDeepSnake<
    CamelCaseObject[ObjectsKey]
  >;
};
// Camel case to snake_case conversion

export type AuthToken = {
  accessToken: string;
  tokenType: string;
  expiry: Date;
  refreshToken: string;
};

export interface AuthTokenResponse extends CamelCaseObjectToDeepSnake<Omit<AuthToken, 'expiry'>> {
  expires_in: number;
}

export enum AuthGrantType {
  PASSWORD = 'password',
  REFRESH_TOKEN = 'refresh_token'
}

export type PasswordAuthCredentials = {
  grant_type: AuthGrantType.PASSWORD;
  username: string;
  password: string;
};

export type RefreshTokenAuthCredentials = {
  grant_type: AuthGrantType.REFRESH_TOKEN;
  refresh_token: string;
};

export type DynamicContext = {
  [key: string]: any;
};

export type IconSet = {
  icon: IconDefinition;
  color: string;
};

export type NoteContent = {
  subtitle: string;
  content: string;
};

export interface UnsavedNoteType {
  title: string;
  language?: string;
  is_published: boolean;
}

export interface SavedNoteResponseType {
  id: string;
}

export interface UpdateNoteType extends UnsavedNoteType {
  cards?: Array<NoteContent>;
}

export interface NoteCardType extends UnsavedNoteType {
  id: string;
}

export interface NoteWithContentType extends NoteCardType {
  cards?: Array<NoteContent>;
}

export enum HTTPMethods {
  POST = 'POST',
  GET = 'GET',
  PATCH = 'PATCH',
  DELETE = 'DELETE'
}

export type GetFilters = {
  is_published__list?: Array<boolean>;
};

export enum EventTypes {
  LOGIN_OPERATION = 'login_operation',
  NOTE_OPERATION = 'note_operation',
  LEGACY_NOTE_OPERATION = 'cheat_sheet_operation'
}

export interface LogEntry {
  id: string;
  event_type: EventTypes;
  message: string;
  user?: string;
  context: Record<string, unknown>;
  timestamp: string;
}
